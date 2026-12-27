# Security policy

## Supported versions

The `master` branch is supported. Security fixes are applied to the default branch; there are no long-term support release lines.

## Reporting a vulnerability

Do not disclose security vulnerabilities in public GitHub issues.

Please report privately through GitHub's private security advisory workflow for
this repository when available, or contact the maintainer through the channels
listed on <https://github.com/hieudoanm>.

Include reproduction steps, affected versions or commits, platform details, and
any relevant logs with secrets and personal data removed.

## Security posture

- language detection runs fully locally with a bundled model — audio or text
  input never leaves the device;
- no pretrained weights are downloaded at runtime; no network calls exist in
  the core pipeline;
- microphone input, where used, is processed in memory only.

## Sensitive areas

Extra review is required for changes involving:

- any addition of network access (there should be none in the core);
- model file loading and parsing;
- audio capture handling.
