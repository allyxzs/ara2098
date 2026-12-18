.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2098 demo
grafico:
	./bin/ara2098 grafico assets/grafico.svg
serve:
	./bin/ara2098 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2098 grafico /tmp/ara2098-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2098-grafico-check.svg
	./bin/ara2098 demo > /dev/null
	./bin/ara2098 timeline exemplo/eventos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
