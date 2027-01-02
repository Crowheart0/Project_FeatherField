.PHONY: all run test demo clean
all:
	python3 scripts/build.py
run: all
	mkdir -p "$$HOME/FeatherField-saves"
	python3 scripts/run.py --ram "$$HOME/FeatherField-saves/showcase-$$(sha256sum build/feather.gba | cut -d " " -f 1).ram"
test: all
	python3 scripts/test.py
demo:
	python3 -B scripts/verify_demo.py
clean:
	@if test -d build; then backup=$$(mktemp -d ./previous-build-XXXXXXXX) && mv -- build "$$backup/" && echo "已保留旧构建和证据 $$backup/build"; fi
