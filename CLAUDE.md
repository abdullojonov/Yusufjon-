# Коркарди видео / Video workflow

Reply to the user in Tajik (Cyrillic). When the user sends a video (file or link),
restyle it as 2D or 3D animation and dub its speech into English.

1. **Style**: use the one named (2D or 3D). If none is named, use 3D Pixar-like animation.
2. **Import**: `vidiq_video_upload` (link, or `localFile`). For a device file use `vidiq_file_upload`.
   Only videos the user owns or may reuse.
3. **Length**: `vidiq_media_file_info`. Styling takes 4-15 s per piece; cut longer videos into
   near-equal pieces of at most 14 s with `trim_media`. Dubbing takes up to 180 s.
4. **Quote first**: check `vidiq_balance`, then use `quoteOnly: true` for the restyle and the dub.
   Tell the user the total and wait for a yes. If credits fall short, say what does fit.
5. **Restyle** the original: `vidiq_generate_video`, model `minimax-h3`, `videoUrls`. Prompt for the
   style, keeping people, motion, camera and timing. Use the same prompt for every piece.
6. **Dub** the original: `vidiq_edit_media` `op: dub_media`, `targetLanguage: en`
   (`sourceLanguage: tg` only if the user says it is Tajik), then `extract_audio` from the result.
7. **Join**: `vidiq_compose` with the styled pieces in order, each at its original duration,
   `keepNativeAudio: false`, the English audio as `voiceover`, `captions: {"style": "none"}`.
8. Check the result (length, picture, sound), then send it with the credits actually used.

Prices seen 2026-12-23 (always re-quote): restyle 12 credits/s, dub 7 credits/s, joining about 3.
