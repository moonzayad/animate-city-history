# Release checklist

- Inspect git status and the staged diff. Ship only the clean snapshot with public examples.
- Check NOTICE.md and any LICENSE. Confirm the rights for code, rendered artwork, fonts, maps and narration separately.
- Run CONTRIBUTING.md tests on a fresh checkout. Run the Blender and Windows OpenGL examples on supported hardware.
- Verify the online mode separately with an authorized API key before announcing live support. No API key is needed in CI.
- Check the public repository name, visibility, description and default branch. Review hosted CI logs before tagging.
- Keep generated footage illustrative until historical and visual review is complete. State the exact renderer and limitations in release notes.
