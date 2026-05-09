import { defineConfig } from "vitepress";

export default defineConfig({
  title: "Roomba 980 Control",
  description: "Windows-friendly serial/Open Interface tools for Roomba 980.",
  base: "/roomba-980-control/",
  cleanUrls: true,
  head: [["link", { rel: "icon", href: "/roomba-980-control/roomba-980-control.svg" }]],
  themeConfig: {
    logo: "/roomba-980-control.svg",
    nav: [
      { text: "Guide", link: "/guide/getting-started" },
      { text: "日本語", link: "/ja/" },
      { text: "GitHub", link: "https://github.com/Sunwood-ai-labs/roomba-980-control" },
    ],
    sidebar: [
      {
        text: "English",
        items: [
          { text: "Overview", link: "/" },
          { text: "Getting Started", link: "/guide/getting-started" },
          { text: "Command Reference", link: "/guide/commands" },
          { text: "Troubleshooting", link: "/guide/troubleshooting" },
        ],
      },
      {
        text: "日本語",
        items: [
          { text: "概要", link: "/ja/" },
          { text: "はじめる", link: "/ja/guide/getting-started" },
          { text: "コマンド", link: "/ja/guide/commands" },
          { text: "トラブルシューティング", link: "/ja/guide/troubleshooting" },
        ],
      },
    ],
    socialLinks: [{ icon: "github", link: "https://github.com/Sunwood-ai-labs/roomba-980-control" }],
    search: {
      provider: "local",
    },
  },
});
