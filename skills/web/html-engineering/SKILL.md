---
name: html-engineering
description: Build semantic, maintainable, standards-based HTML documents and interfaces.
---

# HTML Engineering

## Workflow
Identify document purpose, target browsers, rendering constraints, content model, and accessibility requirements. Prefer native HTML semantics before custom elements or scripting.

## Document structure
- Declare a valid doctype and set the document language on the root element.
- Use a meaningful title, character encoding, viewport metadata, and descriptive page metadata where appropriate.
- Structure content with landmarks and headings in a logical hierarchy.
- Use semantic elements such as nav, main, article, section, aside, header, footer, figure, and time when their meaning fits.
- Use buttons for actions and anchors for navigation; do not substitute clickable div elements for native controls.

## Forms and media
- Associate every form control with a visible label; group related controls with fieldset and legend.
- Use appropriate input types, autocomplete tokens, required states, and clear validation messages.
- Provide useful alternative text for informative images; use empty alt text for decorative images.
- Provide captions or transcripts for media when needed and ensure controls are keyboard accessible.
- Use responsive image sources and explicit dimensions to reduce layout shift.

## Maintainability and performance
- Keep markup valid and avoid unnecessary wrapper elements.
- Use native browser features before adding JavaScript dependencies.
- Load scripts with deliberate defer/async/module behavior and avoid blocking critical rendering.
- Use structured data only when it accurately represents visible page content.
- Avoid inline event handlers and unsafe HTML injection.

## Validation
- Test keyboard navigation, screen-reader landmarks, zoom/reflow, and mobile layouts.
- Validate markup and inspect browser console warnings.
- Test forms with invalid, empty, boundary, and valid values.
- Check links, language declarations, heading structure, and image alternatives.

## Output expectations
Provide semantic HTML with accessible labels and explain browser support assumptions. Do not claim accessibility compliance without testing.
