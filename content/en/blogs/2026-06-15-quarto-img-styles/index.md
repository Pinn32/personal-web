---
title: Quarto Image Centering Styles
date: '2026-06-15'
description: Exploring image centering styles in a Quarto Website and fixing hover
  preview issues.
tags:
- Quarto
- CSS
- Web
- Tips
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190606193.png
aliases:
- /blogs/quarto-img-styles/
---

<style>
	figcaption {
		text-align: center;
	}
</style>

## Summary {#summary}

To achieve all of the following in a Quarto Website:

- Control image width with `rem`
- Cross-reference hover preview displays correctly
- Image centering
- Image caption centering

Use the approach below.

### Step 1: External CSS {#step-1-external-css}

```css
.quarto-float.quarto-figure.quarto-figure-center.anchored {
    width: 100% !important;
}
```

Register it in `_quarto.yml`:

```yaml
format:
  html:
	css:
	  - path/to/style.css
```

### Step 2: Page-level Internal CSS {#step-2-page-level-internal-css}

Add a `<style>` tag at the top of the page (below the YAML block):

```markdown
<style>
	figcaption {
		text-align: center;
	}
</style>
```

### Step 3: Image Inline Styles {#step-3-image-inline-styles}

```markdown
![Caption a](URL){#fig-a style="width:20rem;"}
![Caption b](URL){#fig-b style="width:15rem;"}
```

> This post is implemented using the approach above. Click `</> Code` in the top-right corner of the page to view the full source.

---

Here is the full walkthrough:

## Controlling Image Size {#controlling-image-size}

### The Traditional Approach {#the-traditional-approach}

When writing my Quarto Website, I initially controlled image size using Quarto's built-in `width` attribute:

```markdown
![Caption](image URL){#fig-title width="15%"}
```

This approach is clean and intuitive — no need to write inline styles like `style="width:15%"` — and the results looked good.

<div class="frame" style="max-width:35rem">

<figure id="fig-width-pct-preview"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/1.png" alt="Img Width: Percentage" loading="lazy"><figcaption>Figure 1: Img Width: Percentage</figcaption></figure>

</div>

### Issue 1: Hover Preview Breaks {#issue-1-hover-preview-breaks}

After using cross-references (e.g. `@fig-title`) in the body text, I noticed the hover preview inherited the `width` percentage, causing it to display incorrectly.

<div class="frame" style="max-width:30rem">

<figure id="fig-hover-error"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615184737385.png" alt="Issue 1: Hover Preview Broken" loading="lazy"><figcaption>Figure 2: Issue 1: Hover Preview Broken</figcaption></figure>

</div>

To fix this, I tried switching to `rem` as the width unit, which behaves consistently regardless of page scaling and hover context.

I first tried:

```markdown
![Caption](image URL){#fig-title width="7rem"}
```

This had no effect — Quarto's `width` attribute does not support `rem` (it accepts `px`, percentages, etc.).

I then switched to:

```markdown
![Caption](image URL){#fig-title style="width:7rem;"}
```

### Issue 2: Image No Longer Centers {#issue-2-image-no-longer-centers}

A new problem appeared: the image was no longer centered, and setting `{fig-align="center"}` had no effect.

<div class="frame" style="max-width:35rem">

<figure id="fig-center-error"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190316080.png" alt="Issue 2: Image No Longer Centered" loading="lazy"><figcaption>Figure 3: Issue 2: Image No Longer Centered</figcaption></figure>

</div>

Inspecting with browser DevTools revealed that when `style="width:7rem"` is set, Quarto also constrains the parent container's width to `7rem`.

<div class="frame" style="max-width:35rem">

<figure id="fig-parent-width-limit"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190502775.png" alt="Parent Container Width Constraint" loading="lazy"><figcaption>Figure 4: Parent Container Width Constraint</figcaption></figure>

</div>

Removing the parent container's width constraint restored image centering.

<div class="frame" style="max-width:35rem">

<figure id="fig-remove-parent-width-limit"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190606193.png" alt="Centering Restored" loading="lazy"><figcaption>Figure 5: Centering Restored</figcaption></figure>

</div>

I also tried several other approaches, such as:

```markdown
# Attempt 1
:::{#fig-title width="100%"}
![](image URL){style="width:7rem;"}
Caption
:::

# Attempt 2
:::{#fig-title style="width:100% !important;"}
![Caption](image URL){style="width:7rem;"}
:::

# Attempt 3
:::{#fig-title style="text-align:center; width:100% !important;"}
![](image URL){style="width:7rem;"}
Caption
:::

# ...
```

None of them achieved the desired result.

In the end, I decided to target the parent container directly via CSS, adding this rule to `style.css`:

```css
.quarto-float.quarto-figure.quarto-figure-center.anchored {
    width: 100% !important;
}
```

Combined with the image syntax:

```markdown
![Caption](image URL){#fig-title style="width:7rem;"}
```

This successfully centered the image while keeping the hover preview intact:

<div class="frame" style="max-width:30rem">

<figure id="fig-center-success"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190729348.png" alt="Centering Achieved" loading="lazy"><figcaption>Figure 6: Centering Achieved</figcaption></figure>

</div>

<div class="frame" style="max-width:18rem">

<figure id="fig-hover-success"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190756159.png" alt="Hover Preview Working" loading="lazy"><figcaption>Figure 7: Hover Preview Working</figcaption></figure>

</div>

## Centering Both Image and Caption {#centering-both-image-and-caption}

After fixing image centering, the caption still defaulted to left-aligned.

While Quarto's `fig-cap-location` attribute lets you place the caption at `top`, `bottom`, or `margin`, it does not control alignment.

After testing, the simplest solution is to set alignment directly in the image's inline style:

```markdown
# Method 1

![Caption](image URL){#fig-title style="text-align:center; width:7rem;"}
```

This requires no extra container and no caption separation.

Other viable approaches:

```markdown
# Method 2

:::{#fig-title fig-cap="write caption here"}
![leave empty](image URL){style="text-align:center; width:7rem;"}
:::

# Method 3

:::{#fig-title}
![leave empty](image URL){style="text-align:center; width:7rem;"}
<note: a blank line is required here>
Caption
:::
```

Method 1 has the cleanest syntax and the best code highlighting; Methods 2 and 3 are more verbose and introduce additional container nesting.

<div class="frame" style="max-width:35rem">

<figure id="fig-syntax-highlight"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615190824762.png" alt="Syntax Highlighting" loading="lazy"><figcaption>Figure 8: Syntax Highlighting</figcaption></figure>

</div>

To center all captions on a page, add internal CSS instead:

```markdown
<style>
	figcaption {
		text-align: center;
	}
</style>
```

The image syntax stays the same:

```markdown
![Caption](<image URL>){#fig-title style="width:7rem;"}
```
