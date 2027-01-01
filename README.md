# Forge SI OS · 0.3.1 U19 RC5.11c amd64

Obtain these nine archives together with this manifest for the installation image in ISO.sha256. Seven contain source and two contain notices. Four upstream volumes have earlier names because their bytes are unchanged. DELIVERY.sha256 covers all nine files. SHA256SUMS is the original five-file subset.

- Forge-SI-OS-U19-RC3-Additional-Upstream.zip
- Forge-SI-OS-U19-RC4-Debian-1.zip
- Forge-SI-OS-U19-RC4-Debian-2.zip
- Forge-SI-OS-U19-RC4-Debian-3.zip
- Integration.zip
- Reader-and-Installer-Source-RC5.zip
- Forge-SI-OS-U19-RC5-Licences.zip
- Embedded-MPL.zip
- Embedded-notices.zip

Extract the licences package to read index.html. Use the system component name in the notice index to locate the corresponding Debian source in Integration.zip / Binary-map.csv. See source-members.json for volume names. Retain the original .dsc, tar files, patches and packaging together. In a clean compatible Debian build environment, unpack each .dsc with dpkg-source -x, install the declared build dependencies, apply supplied changes for that component and use dpkg-buildpackage -b -us -uc. Build instructions and the install job are in Integration.zip under Build. Build/installboot.py supersedes the earlier Calamares copy. Follow Build/waydroid-build.md for the native Android integration. See Notices/Office-THIRD-PARTY-SOURCES.zip for Symphonia and the Reader supplement README.txt for Rust and Liberation Sans.

For an optional integrity check, place the seven source archives and both notice archives alongside this manifest and run python3 verify.py . with Python 3.11 or later. Preserve the supplied notices and applicable rights when making changes. Commercial activation is independent of this source set. For help obtaining source contact Static Labs at https://forge-si.ca/about with the ISO version.

This revision changes the ISO checksum record in Integration.zip. Both copies of the Calamares display manager configuration are included. Restore the top copy at /etc/calamares/modules/displaymanager.conf before starting the installer. It selects forge-linux.desktop. See Build/Forge-boot.sh for rebuilding the modified Plymouth theme from the included editable files. The optional coastal wallpaper belongs to the desktop and is not required to build the boot theme. The Debian, Waydroid and Reader inputs are unchanged. Keep all matching downloads with this manifest, separate from any earlier release.

- Embedded-MPL.zip contains registry source archives for the 16 observed MPL versions.
- Embedded-notices.zip maps 218 observed crate versions to applicable upstream documents. The index uses paths relative to the Linux filesystem. String evidence cannot identify every build input. See associated project notices for additional credits.

This customer revision keeps the RC5.11c version and licence. It updates the desktop and removes private applications and their exclusive dependencies. Use the matching Integration.zip and Forge-SI-OS-U19-RC5-Licences.zip here, together with the seven unchanged volumes identified by DELIVERY.sha256. Earlier orders retain their terms. Verify the complete image against ISO.sha256.
