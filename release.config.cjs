/** semantic-release configuration. JavaScript because the footer pattern is a function. */

// The default pattern ignores case and needs no colon, so a wrapped line of
// prose starting "breaking change" released a major version.
const parserOpts = {
  notesPattern: (keywords) => new RegExp(`^(${keywords}):\\s*(.*)`),
};

module.exports = {
  branches: ["main", { name: "next", prerelease: "alpha" }],
  tagFormat: "v${version}",
  plugins: [
    ["@semantic-release/commit-analyzer", { preset: "conventionalcommits", parserOpts }],
    ["@semantic-release/release-notes-generator", { preset: "conventionalcommits", parserOpts }],
    ["@semantic-release/exec", { verifyReleaseCmd: "echo ${nextRelease.version} > .release-version" }],
    ["@semantic-release/github", {
      assets: [{ path: "dist/**" }],
      successComment: false,
      failComment: false,
      releasedLabels: false,
    }],
  ],
};
