#!/bin/bash
# Fetch the CC0 Quaternius mannequin + clips (Universal Animation Library 1 and 2, Standard) from the GitHub
# mirror, pinned to one commit. See NOTES.md for source and licence.
set -e
cd "$(dirname "$0")"
D=assets/quaternius; mkdir -p $D
[ -f $D/UAL1_Standard.fbx ] && [ -f $D/UAL2_Standard.fbx ] && exit 0
T=$(mktemp -d)
git clone -q --filter=blob:none --no-checkout https://github.com/IAFahim/humanoid-clips "$T/r"
git -C "$T/r" checkout -q da6b21774bf831ce5aa82e0fb5d18d675f2cf64a -- com.humanoid.clips/Models/UAL1_Standard.fbx com.humanoid.clips/Models/UAL2_Standard.fbx LICENSE.md
cp "$T/r"/com.humanoid.clips/Models/UAL*_Standard.fbx $D/
cp "$T/r"/LICENSE.md $D/LICENSE-quaternius-mirror.md
rm -rf "$T"
