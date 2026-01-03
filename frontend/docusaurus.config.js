// @ts-check
// `@type` JSDoc annotations allow IDEs and type checkers
// to scan the code and provide helpful autocompletion

const { themes } = require('prism-react-renderer');
const lightCodeTheme = themes.github;
const darkCodeTheme = themes.dracula;


/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'AI-native Textbook: Physical AI & Humanoid Robotics',
  tagline: 'An interactive textbook with embedded RAG chatbot',
  favicon: 'img/logo.svg',

  // Set the production url of your site here
  url: 'http://localhost:3000',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub Pages: https://<USERNAME>.github.io/<REPO>/
  baseUrl: '/',

  // GitHub pages deployment config.
  organizationName: 'governorit',
  projectName: 'hackathon_1',

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: require.resolve('./sidebars.js'),
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/facebook/docusaurus/tree/main/packages/create-docusaurus/templates/shared/',
          routeBasePath: '/', // Serve docs at the root route
          showLastUpdateTime: true,
          showLastUpdateAuthor: true,
        },
        blog: false, // Disable blog if not needed
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
        gtag: {
          trackingID: 'G-XXXXXXXXXX',
          anonymizeIP: true,
        },
        sitemap: {
          changefreq: 'weekly',
          priority: 0.5,
          ignorePatterns: ['/tags/**'],
          filename: 'sitemap.xml',
        },
      }),
    ],
  ],


  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      // Replace with your project's social card
      image: 'img/docusaurus-social-card.jpg',
      announcementBar: {
        id: 'support_us',
        content:
          '⭐ If you like this AI-native textbook, give it a star on <a target="_blank" rel="noopener noreferrer" href="https://github.com/governorit/hackathon_1">GitHub</a>!',
        backgroundColor: '#0f0f1a',
        textColor: '#00d4ff',
        isCloseable: true,
      },
      docs: {
        sidebar: {
          hideable: true,
          autoCollapseCategories: true,
        },
        showLastUpdateTime: true,
        showLastUpdateAuthor: true,
        // Configure table of contents for documentation pages
        tableOfContents: {
          minHeadingLevel: 2,
          maxHeadingLevel: 4,
        },
      },
      theme: {
        customCss: require.resolve('./src/css/custom.css'),
      },
      navbar: {
        title: 'AI Textbook: Physical AI & Robotics',
        logo: {
          alt: 'Robotics Logo',
          src: 'img/logo.svg',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'textbookSidebar',
            position: 'left',
            label: 'Textbook',
          },
          {
            type: 'search',
            position: 'right',
          },
          {
            href: 'https://github.com/governorit/hackathon_1',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Docs',
            items: [
              {
                label: 'Introduction',
                to: '/intro',
              },
              {
                label: 'Module 1: ROS 2',
                to: '/module1/intro-to-ros2',
              },
              {
                label: 'Module 2: Digital Twin',
                to: '/module2/digital-twin-intro',
              },
              {
                label: 'Module 3: AI-Robot Brain',
                to: '/module3/ai-robot-brain-intro',
              },
              {
                label: 'Module 4: VLA + Capstone',
                to: '/module4/capstone-project',
              },
            ],
          },
          {
            title: 'Resources',
            items: [
              {
                label: 'Hardware Requirements',
                to: '/hardware/hardware-requirements',
              },
              {
                label: 'Assessments',
                to: '/assessments/weekly-breakdown',
              },
            ],
          },
          {
            title: 'Community',
            items: [
              {
                label: 'GitHub',
                href: 'https://github.com/governorit/hackathon_1',
              },
              {
                label: 'Issues',
                href: 'https://github.com/governorit/hackathon_1/issues',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} AI-native Textbook Project. Built with Docusaurus.`,
      },
      prism: {
        theme: lightCodeTheme,
        darkTheme: darkCodeTheme,
      },
      docs: {
        sidebar: {
          hideable: true,
          autoCollapseCategories: true,
        },
      },
      // algolia: {
      //   // The application ID provided by Algolia
      //   appId: 'YOUR_APP_ID',
      //
      //   // Public API key: it is safe to commit it
      //   apiKey: 'YOUR_SEARCH_API_KEY',
      //
      //   indexName: 'your-index-name',
      //
      //   // Optional: see doc section below
      //   contextualSearch: true,
      //
      //   // Optional: Replace parts of the item URLs from Algolia. Useful when using the same search index for multiple deployments using a different baseUrl. You can use regexp or string in the `from` param. For example: localhost:3000 vs myCompany.com/docs
      //   replaceSearchResultPathname: {
      //     from: '/docs/',
      //     to: '/',
      //   },
      //
      //   // Optional: Algolia search parameters
      //   searchParameters: {},
      //
      //   // Optional: path for search page that enabled by default (`false` to disable it)
      //   searchPagePath: 'search',
      // },
    }),


};

module.exports = config;