# Accessibility and usability rehearsal

This is a manual checklist, not a conformance certification. Use synthetic data and record the browser, viewport, assistive technology and result. Existing tests do not replace these observations.

## Role entry and forms

- Navigate from welcome through each login and portal using only Tab, Shift+Tab, Enter and Space. Check visible focus and a sensible order.
- Confirm controls have useful accessible names, required fields have labels, and validation is announced or easy to locate without relying on color alone.
- Increase browser zoom to 200%. Look for clipped buttons, unreadable evidence and overlapping navigation.
- Check narrow-screen intake and wide-screen doctor review. Scrolling should preserve access to submit, review and sign-out controls.

## Review and feedback

- Open the assistant with keyboard navigation. Check focus on open/close, loading/retry feedback and discoverable mode labels.
- Compare a finding with the original source. Acceptance, rejection and correction must be understandable without color cues alone.
- Confirm finalization requirements explain what is missing. A failed request must not appear as a successful save.
- Check that a saved draft looks distinct from a completed consultation and that the patient cannot mistake unpublished notes for approved advice.

## Language, theme and voice

- Switch English, Hindi and Punjabi with text already entered. Inputs and canonical branch values should persist.
- Check labels in light/dark themes for legibility. Do not claim numerical contrast compliance without measuring it.
- Test microphone denied/unavailable and speech unsupported. Typing must remain a usable fallback.
- Verify dictated text can be reviewed before saving. Browser speech may use online vendor services even when typed assistant chat is offline.
- Do not assume selected UI language translates historical clinical records or source evidence.

Keep screenshots of failures and turn them into scoped fixes. Useful source entry points: [portal template](../../templates/portal.html), [experience controller](../../static/experience.js), [portal controller](../../static/portal.js), [assistant controller](../../static/chatbot.js).
