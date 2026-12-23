.PHONY: new serve check

new: ## make new title="My title"
	@scripts/new-post "$(title)"

serve: ## Preview at http://localhost:1313, drafts included
	hugo server --buildDrafts

check: ## Build and check the site, like CI does
	rm -rf public
	hugo --gc --minify --panicOnWarning
	python3 .github/site-checks/check_site.py public
