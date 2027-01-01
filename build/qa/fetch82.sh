set -eu
cd build/qa
mkdir -p apt82/lists/partial apt82/pkgs
cd apt82
echo 'deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://archive.ubuntu.com/ubuntu noble main' > noble.list
opts=(-o Dir::Etc::sourcelist="$PWD/noble.list" -o Dir::Etc::sourceparts=- -o Dir::State::Lists="$PWD/lists" -o Dir::Cache="$PWD" -o Acquire::Languages=none -o Acquire::Retries=1 -o Acquire::https::Timeout=12)
apt-get "${opts[@]}" update
cd pkgs
apt-get "${opts[@]}" download qemu-system-arm/noble qemu-system-common/noble qemu-system-data/noble libfuse3-3/noble
for f in *.deb; do dpkg-deb -x "$f" ../local; done
export LD_LIBRARY_PATH="$PWD/../local/usr/lib/x86_64-linux-gnu"
ldd ../local/usr/bin/qemu-system-arm | grep "not found" || true
../local/usr/bin/qemu-system-arm --version
