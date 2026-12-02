# IDAT7215 final revision

Lecture-based revision with 50 knowledge topics, 50 bilingual short-answer templates and 14 worked examination/exercise groups. The two PDFs, editable Word files and web pages share `course.json`.

## Scope

- The local lecture set includes the newly supplied deep-learning and control-system PDFs. `sources.json` records file names, page counts and SHA-256 checksums; original lecture PDFs and exam scans are not redistributed here.
- The 2025 final is covered by question/subquestion; selected 2024/2022 questions and additional lecture exercises supplement it. These are authored reference answers, not official marking schemes.
- The historical format is five questions, choose four, two hours, 25 marks each. It does not establish this year's final instructions.
- The last lecture's slides are unavailable. An earlier automated recording transcript provided context only; the audio has not been checked line by line.
- Noted ambiguities include the 2025 bulb test wording, K-means ties, the slides' proper/strictly-proper terminology, marginal versus BIBO stability, and the two different convolution kernels in adjacent slides.

## Rebuild

Run `tools/build_idat7215_worked.py`, then `tools/export_idat7215.py`. Dependencies are Python, NumPy, SciPy, Matplotlib, python-docx, ReportLab, PyMuPDF and Markdown. The exporter uses Windows Microsoft YaHei fonts. `tools/integrate_idat7215.py` updates the landing-page link and adds a banner to the previous midterm page while retaining its content and storage keys. Do not run integration against an unrelated checkout.

## Validation

- Backpropagation gradients checked by centred finite differences; the update reduces the specified loss.
- 2024 state matrices checked against the independently derived transfer function using SciPy.
- K-means iteration membership and centroid values numerically checked with the stated tie convention.
- Original exam diagrams visually inspected, including the −8 zero and initial neural-network weights.
- PDFs checked for extractable text and visually inspected at representative pages.
- Browser checks cover search/module/favourite filters, persistent notes and mastery, hidden answers, four-of-five validation, timer persistence/expiry, backup import/export, mobile width and document links. The self-assessment does not claim automated marking.

The prior midterm page remains at `../index.html`. Its question bank and progress storage are unchanged; the new final page uses the distinct `idat7215.final.v1` localStorage key and supports portable JSON backups.
