# Getting Support

If you need help with Caelestia, have a question, or encounter an issue, the following resources are available to you.

## Before Asking for Help

Before requesting assistance, please:

* Read the relevant repository's README and documentation.
* Search existing discussions and both open and closed issues.
* Check whether your issue has already been resolved in a newer release.
* Consider whether any local modifications or configuration changes may be contributing to the problem.

## Getting Help

For general questions, installation assistance, configuration help, and troubleshooting, please use either our [Discord][discord] (preferred for quicker responses) or [GitHub Discussions][discussions].

When requesting assistance, please provide as much relevant information as possible, including:

* Your distribution and desktop environment or compositor.
* Your installation method (e.g. AUR, Nix, or manual installation).
* The output of `caelestia -v`, if available.
* A description of the problem and the expected behavior.
* Steps to reproduce the problem, where applicable.
* Relevant configuration, logs, screenshots, or recordings.
* Any troubleshooting steps you have already attempted.

Please remove any sensitive or personal information before sharing logs or configuration files.

## Reporting Bugs

If you believe you have encountered a bug, please open an issue in the appropriate repository using the provided issue template, where available.

| Repository        | Scope                                                                                                                 |
| ----------------- | --------------------------------------------------------------------------------------------------------------------- |
| [caelestia][dots] | Dotfiles, installation manifest, keybindings, and bundled configurations                                              |
| [shell][shell]    | Desktop shell, bar, dashboard, launcher, notifications, and other shell components                                    |
| [cli][cli]        | Command-line interface (`caelestia`), commands, and interactive installer                                             |
| [lib][lib]        | Shared library functionality, including theming, screen recording, IPC, and package management                        |

For other Caelestia projects, please use the corresponding repository's issue tracker.

If you are unsure whether something is a bug or where to report it, feel free to ask on our [Discord server][discord] or [GitHub Discussions][discussions].

If the affected component is unclear, report the issue in the repository corresponding to the functionality you were using. Maintainers can transfer the issue if necessary.

Please reserve GitHub issues for bug reports and feature requests.

## Requesting Features

Before submitting a feature request, please search existing issues and discussions to see whether the feature has already been proposed.

If a similar request exists, consider adding a reaction or contributing additional information to the existing discussion.

Otherwise, open a feature request in the appropriate repository using the provided template, where available.

Submitting a feature request does not guarantee its acceptance or implementation.

## Support Scope

Support is primarily provided for the environments, dependencies, and installation methods documented by each project.

Assistance with unsupported environments, third-party modifications, custom configurations, and unofficial packages may be provided at the discretion of maintainers but is not guaranteed.

Issues originating from upstream dependencies or unrelated software may be redirected to the appropriate upstream project.
Where practical, maintainers may assist in identifying the source of the issue.

## Support Expectations

Caelestia is maintained by volunteers who contribute their time and expertise to the project. Response times and resolutions cannot be guaranteed.

Please be patient, respectful, and considerate of the availability of maintainers and other community members.

Avoid repeatedly mentioning maintainers, sending unsolicited private support requests, or creating duplicate issues to attract attention.

If you have already requested assistance elsewhere, please link to the existing discussion and include any relevant findings to avoid duplicating troubleshooting efforts.

All participation is subject to our [Code of Conduct][coc].

[discord]: https://caelestiashell.com/discord
[discussions]: https://github.com/caelestia-dots/shell/discussions
[dots]: https://github.com/caelestia-dots/caelestia/issues
[shell]: https://github.com/caelestia-dots/shell/issues
[cli]: https://github.com/caelestia-dots/cli/issues
[lib]: https://github.com/caelestia-dots/lib/issues
[coc]: https://github.com/caelestia-dots/.github/blob/main/docs/CODE_OF_CONDUCT.md
