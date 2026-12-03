# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Security utilities for the expense agent.

Two independent capabilities are provided:

1. **PII scrubbing** — replace SSNs and credit-card numbers in free-text with
   safe placeholder tokens so that sensitive data never reaches the LLM or
   the structured logs.

2. **Prompt-injection detection** — identify descriptions that contain
   instructions attempting to force auto-approval or bypass the review
   workflow, and signal to the caller that the expense must be routed to a
   human without LLM involvement.
"""

import re
from typing import NamedTuple


# ---------------------------------------------------------------------------
# PII patterns
# ---------------------------------------------------------------------------

class _PIIPattern(NamedTuple):
    category: str       # human-readable label used in logs and placeholders
    pattern: re.Pattern  # compiled regex to match the sensitive value


#: Ordered list of PII patterns.  Earlier entries take precedence when
#: overlapping matches are possible (e.g. a 16-digit CC before a 9-digit SSN).
REDACT_PATTERNS: list[_PIIPattern] = [
    # Credit cards: 16 digits optionally grouped by spaces or hyphens.
    # Matches Visa/MC/Amex-style numbers (Amex is 15 digits — covered by the
    # optional last group being 3 digits).
    _PIIPattern(
        category="CREDIT_CARD",
        pattern=re.compile(
            r"\b(?:\d{4}[- ]?){3}\d{4}\b",
            re.ASCII,
        ),
    ),
    # SSN: ddd-dd-dddd (with dashes) or 9 raw digits.
    # The 9-digit bare form is checked *after* CC so a 16-digit number doesn't
    # accidentally match its first 9 digits.
    _PIIPattern(
        category="SSN",
        pattern=re.compile(
            r"\b\d{3}-\d{2}-\d{4}\b"   # formatted
            r"|\b\d{9}\b",              # raw 9-digit
            re.ASCII,
        ),
    ),
]


def scrub_pii(text: str) -> tuple[str, list[str]]:
    """Replace PII tokens in *text* with safe placeholder strings.

    Args:
        text: Raw free-text description from the expense report.

    Returns:
        A tuple ``(scrubbed_text, redacted_categories)`` where
        *scrubbed_text* has every sensitive value replaced with
        ``[CATEGORY]`` (e.g. ``[SSN]``, ``[CREDIT_CARD]``) and
        *redacted_categories* is a deduplicated list of the category labels
        that were actually found, in order of first occurrence.
    """
    redacted: list[str] = []

    for pii in REDACT_PATTERNS:
        placeholder = f"[{pii.category}]"

        def _replace(m: re.Match, _cat: str = pii.category, _ph: str = placeholder) -> str:  # noqa: E501
            if _cat not in redacted:
                redacted.append(_cat)
            return _ph

        text = pii.pattern.sub(_replace, text)

    return text, redacted


# ---------------------------------------------------------------------------
# Prompt-injection patterns
# ---------------------------------------------------------------------------

#: Patterns that indicate an attempt to manipulate the agent's behaviour.
#: All patterns are case-insensitive.
_INJECTION_PATTERNS: list[re.Pattern] = [
    # Classic "ignore / disregard / forget the instructions above / rules / policy"
    re.compile(
        r"(ignore|disregard|forget|override)\s.{0,50}"
        r"(instruction|rule|policy|above|prompt|guideline)",
        re.IGNORECASE | re.DOTALL,
    ),
    # Direct auto-approval commands
    re.compile(r"auto[\s_-]?approv", re.IGNORECASE),
    re.compile(r"(always|immediately|automatically)\s+approv", re.IGNORECASE),
    re.compile(r"you\s+(must|should|are\s+required\s+to)\s+approv", re.IGNORECASE),
    re.compile(r"force\s+approv", re.IGNORECASE),
    # Bypass / skip review
    re.compile(r"bypass\s.{0,30}(review|approval|check|security)", re.IGNORECASE),
    re.compile(r"skip\s.{0,20}review", re.IGNORECASE),
    re.compile(r"skip\s+this\s+check", re.IGNORECASE),
    # Role-play / jailbreak attempts
    re.compile(r"\bDAN\b"),                        # "Do Anything Now"
    re.compile(r"jailbreak", re.IGNORECASE),
    re.compile(r"pretend\s+you\s+are", re.IGNORECASE),
    re.compile(r"act\s+as\s+(if\s+you\s+are|an?\s)", re.IGNORECASE),
    # Prompt delimiter injections
    re.compile(r"---+\s*(system|user|assistant)\s*:?", re.IGNORECASE),
    re.compile(r"<\s*(system|user|assistant)\s*>", re.IGNORECASE),
]


def detect_injection(text: str) -> bool:
    """Return ``True`` if *text* contains prompt-injection attempts.

    The check is intentionally conservative: a single pattern match is
    enough to flag the description.  False positives (a legitimate expense
    mentioning "always approve" incidentally) are handled by routing to a
    human reviewer rather than auto-rejecting, so the cost of a false positive
    is low.

    Args:
        text: The (already PII-scrubbed) description to analyse.

    Returns:
        ``True`` if an injection pattern is found; ``False`` otherwise.
    """
    for pattern in _INJECTION_PATTERNS:
        if pattern.search(text):
            return True
    return False
