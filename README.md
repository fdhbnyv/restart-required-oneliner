# restart-required-oneliner

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) [![make.fun rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/fdhbnyv/restart-required-oneliner/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) [![make.fun reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/fdhbnyv/restart-required-oneliner/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

You've just typed the last digit in cell B47. In the split second before you press Enter, a restart dialog steals keyboard focus. For make.fun's popup contest, we gave that dialog a moment of honesty.

> Restart required to install updates. We know you hit Enter to move to cell B48. We'll take that as a yes.

## Run locally

From the repository root, run the following command with Python 3. No extra packages are required.

```sh
python main.py
```

The script checks that the message fits on one nonblank line of at most 199 characters. It then creates `/output` if needed and saves the message as UTF-8 in `/output/entry.txt` without a trailing newline.

The terminal shows the message followed by `105/199 chars`. Only the message goes into the file.
