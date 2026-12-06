import { withMermaid } from 'vitepress-plugin-mermaid'
import apiSidebar from '../api/_sidebar.json'

// one sidebar for every page but the API, in reading order: the "previous" and "next" links at the bottom of a page
// follow it, so the documentation reads from the first page to the last
const docs = [
  {
    text: 'Start here',
    items: [
      { text: 'Introduction', link: '/guide/' },
      { text: 'Installation', link: '/guide/install' },
    ],
  },
  {
    text: 'Tutorial',
    items: [
      { text: 'Overview',                    link: '/manual/' },
      { text: '1. A first command line',     link: '/manual/tutorial/01-first-cli' },
      { text: '2. Options of every kind',    link: '/manual/tutorial/02-options' },
      { text: '3. Lists and parameters',     link: '/manual/tutorial/03-lists' },
      { text: '4. Commands',                 link: '/manual/tutorial/04-commands' },
      { text: '5. Values from everywhere',   link: '/manual/tutorial/05-sources' },
      { text: '6. Validation',               link: '/manual/tutorial/06-validation' },
      { text: '7. Shipping it',              link: '/manual/tutorial/07-shipping' },
      { text: '8. Testing the command line', link: '/manual/tutorial/08-testing' },
      { text: '9. Asking the user',          link: '/manual/tutorial/09-asking' },
      { text: '10. Calling it from other programs', link: '/manual/tutorial/10-agents' },
    ],
  },
  {
    text: 'Recipes',
    items: [
      { text: 'Cookbook', link: '/manual/cookbook' },
    ],
  },
  {
    text: 'Reference',
    items: [
      { text: 'Feature map',              link: '/guide/features' },
      { text: 'Defining Arguments',       link: '/guide/arguments' },
      { text: 'Parsing & Getting Values', link: '/guide/parsing' },
      { text: 'Subcommands',              link: '/guide/subcommands' },
      { text: 'Advanced Features',        link: '/guide/advanced' },
      { text: 'Output Formats',           link: '/guide/output' },
      { text: 'Machine-readable Interfaces', link: '/guide/machine' },
      { text: 'Interactive Menus',        link: '/guide/menu' },
      { text: 'Error Codes',              link: '/guide/errors' },
    ],
  },
  {
    text: 'Project',
    items: [
      { text: 'Upgrading',    link: '/guide/migration' },
      { text: 'Changelog',    link: '/guide/changelog' },
      { text: 'Contributing', link: '/guide/contributing' },
    ],
  },
]

export default withMermaid({
  title: 'FLAP Documentation',
  description: 'Fortran command Line Arguments Parser for poor people',
  base: '/FLAP/',
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/FLAP/favicon.svg' }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/FLAP/favicon-32.png' }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/FLAP/favicon-16.png' }],
    ['link', { rel: 'apple-touch-icon', sizes: '180x180', href: '/FLAP/apple-touch-icon.png' }],
    ['meta', { name: 'theme-color', content: '#f5f6f0', media: '(prefers-color-scheme: light)' }],
    ['meta', { name: 'theme-color', content: '#0a0f0b', media: '(prefers-color-scheme: dark)' }],
  ],
  // the Open Graph card: the preview social sites and chats show for a link to these pages; the image,
  // docs/public/og.png, is made by scripts/og_card.py (and is also the GitHub social preview)
  transformHead({ pageData, siteData }) {
    const site = `https://szaghi.github.io${siteData.base}`
    const page = pageData.relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '.html')
    const title = pageData.title && pageData.title !== siteData.title ? `${pageData.title} | ${siteData.title}` : siteData.title
    return [
      ['meta', { property: 'og:type', content: 'website' }],
      ['meta', { property: 'og:site_name', content: siteData.title }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: pageData.description || siteData.description }],
      ['meta', { property: 'og:url', content: site + page }],
      ['meta', { property: 'og:image', content: `${site}og.png` }],
      ['meta', { property: 'og:image:width', content: '1280' }],
      ['meta', { property: 'og:image:height', content: '640' }],
      ['meta', { property: 'og:image:alt', content: `${siteData.title}: ${siteData.description}` }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ]
  },
  srcExclude: ['ford.md'],
  markdown: {
    math: true,
    languages: ['fortran-free-form', 'fortran-fixed-form'],
    languageAlias: {
      'fortran': 'fortran-free-form',
      'f90': 'fortran-free-form',
      'f95': 'fortran-free-form',
      'f03': 'fortran-free-form',
      'f08': 'fortran-free-form',
      'f77': 'fortran-fixed-form',
    },
  },
  themeConfig: {
    logo: { light: '/favicon.svg', dark: '/favicon-dark.svg', alt: 'FLAP' },
    siteTitle: 'FLAP',
    socialLinks: [{ icon: 'github', link: 'https://github.com/szaghi/FLAP' }],
    footer: {
      message: 'Released under GPL v3, BSD 2-Clause, BSD 3-Clause or MIT, at your choice.',
    },
    outline: { level: [2, 3] },
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Start here', link: '/guide/', activeMatch: '^/guide/(index|install)' },
      { text: 'Tutorial', link: '/manual/tutorial/01-first-cli', activeMatch: '^/manual/(index|tutorial/)' },
      { text: 'Cookbook', link: '/manual/cookbook', activeMatch: '^/manual/cookbook' },
      {
        text: 'Reference',
        link: '/guide/features',
        activeMatch: '^/guide/(features|arguments|parsing|subcommands|advanced|output|machine|menu|errors)',
      },
      { text: 'API', link: '/api/' },
      {
        text: 'Project',
        items: [
          { text: 'Upgrading',    link: '/guide/migration' },
          { text: 'Changelog',    link: '/guide/changelog' },
          { text: 'Contributing', link: '/guide/contributing' },
        ],
      },
    ],
    sidebar: {
      '/guide/': docs,
      '/manual/': docs,
      '/api/': [
        {
          text: 'API Reference',
          items: [
            { text: 'Overview', link: '/api/' },
          ],
        },
        ...apiSidebar,
      ],
    },
    search: {
      provider: 'local',
    },
  },
  mermaid: {},
  vite: {
    // Build with an explicit modern JS target so the docs compile regardless of
    // which mermaid/vitepress/esbuild versions npm resolves. Vite's default
    // es2020 target forces esbuild to down-level modern syntax (e.g. the
    // destructuring mermaid 11.16+ emits), which it refuses to do and the build
    // dies. es2022 needs no lowering and is within VitePress's browser floor.
    build: {
      target: 'es2022',
    },
  },
})
