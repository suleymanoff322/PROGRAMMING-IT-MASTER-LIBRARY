---
name: css-engineering
description: Create responsive, maintainable, performant CSS layouts and design systems.
---

# CSS Engineering

## Workflow
Establish supported browsers, design tokens, layout constraints, responsive breakpoints, typography, and accessibility requirements before implementation.

## Architecture
- Prefer component-scoped or clearly layered styles and consistent naming conventions.
- Define design tokens with custom properties for color, spacing, typography, radii, and motion.
- Use a deliberate cascade strategy; avoid unnecessary specificity and excessive !important.
- Keep selectors simple and avoid styling based on fragile DOM structure.
- Use logical properties where practical for internationalized layouts.

## Layout and responsiveness
- Prefer Flexbox for one-dimensional layout and Grid for two-dimensional layout.
- Build fluid layouts with intrinsic sizing, minmax, clamp, and content-aware breakpoints.
- Avoid fixed widths that cause overflow; test narrow viewports and large text.
- Use responsive images and reserve space to reduce layout shifts.
- Test right-to-left content and long translated strings when localization matters.

## Accessibility
- Preserve visible focus indicators and sufficient text/UI contrast.
- Do not communicate state using color alone.
- Respect prefers-reduced-motion and avoid flashing or unnecessary animation.
- Ensure hover interactions have keyboard and touch equivalents.
- Avoid disabling zoom or relying on tiny fixed text.

## Performance
- Remove unused CSS and avoid overly broad expensive selectors when profiling shows a problem.
- Minimize layout thrashing; animate transform and opacity where appropriate.
- Load fonts responsibly and use fallbacks.
- Avoid large unbounded shadows, filters, and animation workloads on low-power devices.

## Validation
Test responsive breakpoints, zoom, keyboard focus, reduced motion, dark mode if supported, and cross-browser rendering. Use browser developer tools to inspect computed styles and layout shifts.

## Output expectations
Explain design assumptions and browser support. Keep styles maintainable and verify responsive and accessibility behavior rather than asserting it.
