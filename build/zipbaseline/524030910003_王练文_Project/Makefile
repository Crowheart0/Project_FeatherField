.PHONY: all run test demo clean
all:
	python3 scripts/build.py
run: all
	python3 scripts/run.py
test: all
	python3 scripts/test.py
demo: all
	python3 scripts/record_demo.py
clean:
	python3 -c "import shutil; shutil.rmtree('build', ignore_errors=True)"
