---
name: Claude Certifications
colors:
  surface: '#131312'
  surface-dim: '#131312'
  surface-bright: '#3a3938'
  surface-container-lowest: '#0e0e0d'
  surface-container-low: '#1c1c1a'
  surface-container: '#20201e'
  surface-container-high: '#2a2a29'
  surface-container-highest: '#353533'
  on-surface: '#e5e2e0'
  on-surface-variant: '#dbc1b9'
  inverse-surface: '#e5e2e0'
  inverse-on-surface: '#31302f'
  outline: '#a38c85'
  outline-variant: '#55433d'
  surface-tint: '#ffb59e'
  primary: '#ffb59e'
  on-primary: '#5c1902'
  primary-container: '#d97757'
  on-primary-container: '#541400'
  inverse-primary: '#99462a'
  secondary: '#c9c6be'
  on-secondary: '#31312b'
  secondary-container: '#4a4943'
  on-secondary-container: '#bbb8b0'
  tertiary: '#5edac7'
  on-tertiary: '#003731'
  tertiary-container: '#09a493'
  on-tertiary-container: '#00312b'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#ffdbd0'
  primary-fixed-dim: '#ffb59e'
  on-primary-fixed: '#390b00'
  on-primary-fixed-variant: '#7a2f15'
  secondary-fixed: '#e5e2d9'
  secondary-fixed-dim: '#c9c6be'
  on-secondary-fixed: '#1c1c17'
  on-secondary-fixed-variant: '#484741'
  tertiary-fixed: '#7df7e3'
  tertiary-fixed-dim: '#5edac7'
  on-tertiary-fixed: '#00201c'
  on-tertiary-fixed-variant: '#005047'
  background: '#131312'
  on-background: '#e5e2e0'
  surface-variant: '#353533'
  surface-elevated: '#1D1D1B'
  surface-interactive: '#262624'
  border-warm: '#33322F'
  text-primary: '#F4F3EE'
  text-secondary: '#A8A69E'
typography:
  headline-xl:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '600'
    lineHeight: 48px
    letterSpacing: -0.02em
  headline-xl-mobile:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: '600'
    lineHeight: 38px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.015em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.015em
  headline-md:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 30px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 26px
  body-lg:
    fontFamily: Inter
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  label-lg:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
    letterSpacing: 0.02em
  label-md:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.03em
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
    letterSpacing: 0.04em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1.5rem
  margin: 2rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2.5rem
---

## Brand & Style

This design system supports a technical documentation and certification hub built for focused, extended study sessions. The target audience consists of software engineers, solution architects, and technical practitioners preparing for proctored certification exams. The interface should evoke calm authority, clarity, and low-fatigue concentration—eliminating visual noise so learners can absorb dense technical material, practice exam questions, and navigate complex curricula effortlessly.

The visual language blends **Minimalism** with **Corporate / Modern** structure. Deep, warm charcoal surfaces replace harsh pure-black backgrounds to reduce eye strain during long reading sessions, while a signature warm terracotta accent guides attention to primary actions, active navigation states, and key interactive controls. High-contrast typography and disciplined spacing ensure that data tables, code-like exam identifiers, and interactive quiz cards remain scannable and unambiguous.

## Colors

The palette is anchored in a warm dark-mode hierarchy designed for sustained readability:

- **Background & Surfaces**: `#141413` serves as the primary canvas. Elevated containers—such as quiz cards, callout blocks, and table headers—step up to `#1D1D1B`, while interactive states (hover, active list items, input fields) use `#262624`.
- **Borders**: Subtle warm borders (`#33322F`) define structure without creating harsh, high-contrast grid lines.
- **Typography**: Crisp off-white (`#F4F3EE`) is reserved for primary headings, body copy, and key table values. Muted warm gray (`#A8A69E`) handles secondary metadata, captions, and inactive navigation links.
- **Primary Accent**: Warm terracotta (`#D97757`) is used sparingly and purposefully for primary CTAs, active sidebar indicators, focus rings, and interactive highlights.

## Typography

**Inter** provides a clean, neutral sans-serif foundation for all documentation prose, headings, and UI controls, ensuring high legibility at both display and body sizes. **JetBrains Mono** is paired exclusively for exam codes (e.g., `CCAO-F`, `CCDV-F`), status badges, keyboard shortcuts, and technical metadata.

- **Line Length & Rhythm**: Long-form documentation body text (`body-md` / `body-lg`) should be constrained to a comfortable 65–75ch measure with generous line heights (`1.6`–`1.65`) to prevent eye fatigue.
- **Responsive Scaling**: Display headings larger than `32px` step down to mobile-specific tokens (`headline-xl-mobile`, `headline-lg-mobile`) on narrow viewports to preserve hierarchy without wrapping awkwardly.

## Layout & Spacing

The layout uses a **12-column fluid grid** optimized for a three-pane documentation architecture: a persistent left navigation sidebar, a central reading and interactive workspace, and a right-hand "On this page" table of contents.

- **Desktop (`>= 1024px`)**: Left sidebar (`260px` fixed), fluid center column (capped at `780px`–`840px` for optimal reading), and right TOC (`220px` fixed), separated by `1.5rem` gutters and `2rem` outer margins.
- **Tablet (`768px`–`1023px`)**: The right TOC collapses into an inline expandable summary at the top of the article; the left sidebar remains accessible via a slide-over drawer.
- **Mobile (`< 768px`)**: Single-column fluid layout with `1rem` outer margins and `1rem` gutters. All multi-column certification grids and tables stack or enable horizontal scrolling with clear edge indicators.

## Elevation & Depth

Hierarchy in dark mode is communicated through **tonal layers** paired with **low-contrast warm outlines**, avoiding heavy drop shadows that muddy dark surfaces.

- **Base Canvas (`#141413`)**: The lowest visual plane for main page backgrounds.
- **Elevated Surfaces (`#1D1D1B`)**: Used for interactive quiz cards, certification overview cards, and admonition callouts. Always framed by a `1px solid #33322F` border.
- **Interactive Surfaces (`#262624`)**: Applied to hover states, active quiz options, and form inputs to provide immediate tactile feedback.
- **Focus & Active States**: A `2px` ring in `#D97757` (at 40%–100% opacity depending on context) clearly marks keyboard focus and selected states.

## Shapes

A **Soft (`roundedness: 1`)** shape language balances technical precision with modern approachability. Standard interactive elements—buttons, inputs, and quiz option rows—use `0.25rem` (`4px`) radii. Larger containers such as quiz cards, callout blocks, and data table wrappers use `0.5rem` (`8px`) radii, while exam code badges and status chips use `0.25rem` (`4px`) to maintain a crisp, structured appearance.

## Components

- **Buttons**: Primary buttons use `#D97757` fill with `#141413` or `#F4F3EE` high-contrast text and `0.25rem` radius. Secondary buttons use `#262624` fill with a `1px solid #33322F` border and `#F4F3EE` text.
- **Chips & Exam Badges**: Styled in `JetBrains Mono` (`label-sm` / `label-md`) with `#262624` background, `1px solid #33322F` border, and `#F4F3EE` text. Active or featured exam codes use a subtle `#D97757` border tint.
- **Interactive Quiz Cards**: Elevated `#1D1D1B` containers with `0.5rem` radius and `1.5rem` internal padding. Question stems use `headline-sm` in `#F4F3EE`. Answer options are full-width interactive rows (`#262624` on hover) with custom radio/checkbox indicators; selected states highlight with a `#D97757` border.
- **Data Tables**: High-contrast tables use `#1D1D1B` header rows with `#A8A69E` uppercase/monospace labels, `#141413` body rows separated by `1px solid #33322F` horizontal dividers, and `#262624` row hover states.
- **Input Fields & Search**: `#262624` background, `1px solid #33322F` border, `#F4F3EE` input text, and `#A8A69E` placeholder text. Focus transitions the border to `#D97757`.
- **Callouts & Admonitions**: `#1D1D1B` background with a `3px` left accent border (`#D97757` for tips/highlights, `#A8A69E` for neutral notes) and `0.5rem` radius.