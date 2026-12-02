# Prompt: fetch a puzzle description as Markdown

Use this with Claude in Chrome, in a browser where you're logged in to Advent of Code. Replace `YEAR` and `DAY` in the URL, then paste the result into that day's `README.md`, below the title and puzzle source link.

`````
Go to https://adventofcode.com/YEAR/day/DAY and convert the puzzle description to Markdown. I'll paste it into a README file. Copy the text exactly: don't summarise, paraphrase, fix or shorten anything.

What to include:
- Every <article class="day-desc"> on the page. If I'm logged in and have solved Part One, there will be a second article for Part Two. Include it too, after Part One.
- Leave out everything else: the site header, sidebar, puzzle input link, answer form, "Your puzzle answer was..." lines and footer.

Formatting rules:
- Skip the "--- Day N: Title ---" heading line. My README already has it.
- Write the Part Two heading ("--- Part Two ---") as `## Part Two`.
- Plain paragraphs: one blank line between them, and don't wrap lines.
- <em>text</em> → **text**
- <code>text</code> → `text`
- <code><em>text</em></code> → **`text`**
- <pre><code>...</code></pre> → a fenced block that starts with ```text. Keep the contents exactly as they are, including spacing, blank lines and any ^ marker lines. Don't add Markdown formatting inside these blocks.
- <ul>/<li> → "- " list items. Keep any inline formatting in them.
- <a href="...">text</a> → [text](url). Make relative links absolute with https://adventofcode.com.
- Some text is shown only when hovered (the title attribute on <span> elements). Leave it out.

Output:
Give me the whole result in ONE code block that starts with ````markdown and ends with ````, with four backticks so the ```text blocks inside it stay intact. Don't add anything before or after it. If you can't read part of the page, say so outside the code block. Don't guess at missing text.
`````
