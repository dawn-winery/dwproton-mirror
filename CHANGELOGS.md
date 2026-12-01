# Changelog

## [dwproton-11.0-18]
- Fixed Azur Promilia stuck on a black screen at launch, due to the user agreement popup not being shown.
- Backported `wminet_utils` from upstream Wine, fixing the Wuthering Waves launcher not detecting free disk space.

## [dwproton-11.0-17]
- Updated Proton and components to `cachyos-11.0-20261107-proton-dev`
- Forced `SteamOS=1` only for Wuthering Waves' launcher, should help after the 3.8 update
- Fixed white in-game browser pages in Wuthering Waves after the 3.8 update (https://dawn.wine/dawn-winery/dwproton/issues/86)
  - Thanks a lot to [xkeyC](https://dawn.wine/xkeyC) for providing the solution and [MrLGamer](https://github.com/MrLGamer) for helping in looking into the issue.
  - There's been reports that `SteamOS=1` should also fix this issues, but as of right now it also breaks FSR3 compatibility. For now, default experience should be the best.

## [dwproton-11.0-0]

- Changelogs init