---
name: web-accessibility
description: Design and test inclusive web experiences using WCAG-aligned practices.
---

# Web Accessibility Engineering

## Scope and baseline
Treat accessibility as a product requirement. Confirm applicable standard and version, target conformance level, user needs, assistive technologies, and legal or organizational requirements. WCAG conformance requires evaluation; automated scans alone cannot prove it.

## Semantic foundations
- Use native HTML controls, landmarks, headings, lists, tables, and form semantics.
- Ensure every control has an accessible name, role, state, and value.
- Associate labels, instructions, errors, and help text programmatically.
- Use ARIA only when native HTML cannot express the required semantics; do not override native roles casually.
- Keep focus order logical and ensure keyboard access to all functionality.

## Visual and interaction design
- Verify text and non-text contrast against the selected WCAG criteria.
- Do not rely on color, shape, sound, or position alone to communicate meaning.
- Support text resizing, zoom, reflow, orientation, and responsive layouts.
- Provide visible focus and predictable focus management for dialogs, menus, and dynamic updates.
- Respect reduced-motion preferences and avoid seizure-triggering content.
- Make touch targets usable and avoid time limits where possible.

## Dynamic applications
- Announce important status changes without overwhelming screen readers.
- Move focus intentionally after route changes, modal opening/closing, and validation failures.
- Ensure custom widgets implement expected keyboard patterns and state announcements.
- Keep DOM order meaningful even when visual layout changes.

## Testing process
1. Run automated checks to find common issues, not to certify conformance.
2. Complete keyboard-only testing.
3. Test representative screen-reader/browser combinations.
4. Check zoom, reflow, contrast, captions, forms, errors, and dynamic content.
5. Include people with disabilities in usability testing when feasible.
6. Record findings, severity, affected journeys, remediation, and retest evidence.

## Output expectations
State the WCAG version/level being evaluated and identify manual test coverage. Never claim legal compliance or full accessibility based only on an automated scan.
