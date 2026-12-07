# Historical CTB TITAN Miner — developer preview 0.0.1

> This is the original experimental miner source. The separate Windows production Solo Mining application has demonstrated native SHA-256d block production, including blocks 605–606 after CTBV7 deployment. See [current milestones](../ROADMAP.md). This historical preview is not the production installer.

Local development only. This is opt-in CPU proof-of-work against the existing local CTB block prototype. It does not connect to a real network, generate transferable CTB, use wallet keys or send funds. No installer or Android/iOS app is delivered.

## Run (Python 3.10+)
From the repository root:

```sh
python -m miner
python -m miner --start --mode eco --seconds 30 --max-blocks 10
python -m miner.desktop
python -m unittest discover -s miner/tests -v
```

The first command only shows help. Desktop requires Tkinter and a graphical session. Windows, Linux and macOS are intended targets; CI checks the command-line engine on each OS, not the graphical interface. No background service, browser mining, autostart or remote execution is included.

The engine measures actual hash attempts per wall-clock second, including idle intervals. One worker uses approximate active duty cycles of 20%, 50% and 85%; these are not guaranteed total-device CPU limits. Sessions end after at most 300 seconds or 100 blocks; desktop defaults to 60 seconds and 100 blocks. Stop is cooperative. Hashes use the temporary SHA-256d development backend, not RandomX. Temperature is not monitored; stop on overheating and use low mode. Experimental units are reset each session and have no monetary value.

## Mobile roadmap
Android: explicit manual opt-in, foreground-visible activity, thermal and battery guards, memory/architecture compatibility tests, signed APK and user-controlled stop. No mining before approval. iOS: remote monitoring and management only. Both are pending implementation. Native RandomX, signed transactions, network nodes, pools and payouts are separate development gates.
