# Language selection

Write skill instructions and code identifiers in English. Accept any language in the request. Maintain three distinct settings.

- Report language defaults to the user's language. Generate the final handoff, QA and assumptions in that language.
- Viewer language may be auto, ar, en or an added locale. The viewer selects a supported URL lang parameter first, project preference second, browser language third, English last. Use --language ar or --language en to override the project. Test ?lang=ar and ?lang=en. Select the language using the on-screen control without reloading, losing camera pose or changing the building's handedness.
- Source labels remain verbatim in the private evidence. Give display labels distinct translations. Keep unit codes, proper names and dimension notation intact. Translate terms in context, e.g. majlis, family lounge, pantry, service terrace and roof annex.

Arabic and English ship in dist/tour.mjs. For another locale, translate every key in its English words dictionary and add the complete object under the project's languages field keyed by a BCP 47 language code. Add a label in the target language and dir equal to rtl or ltr. Add the same code on title, every floor, room and station. The renderer falls back to English for missing labels. A custom locale is complete only after detecting untranslated UI and verifying accented text or shaping. Never insert raw HTML in labels.

For RTL set document language and direction, mirror HUD alignment, isolate mixed Latin letters and numbers, keep plan direction and movement axes fixed, and test the longest place name on a narrow phone. Present dimensions with the multiplication sign and square metres. Check that controls remain reachable after resizing and language changes. Translate accessibility names as well as visible text.
