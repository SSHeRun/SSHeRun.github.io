// @ts-check

import { unified } from '@astrojs/markdown-remark';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';
import mermaid from 'astro-mermaid';
import { defineConfig } from 'astro/config';
import remarkFigureCaption from './src/plugins/remark-figure-caption.mjs';
import remarkTableWrapper from './src/plugins/remark-table-wrapper.mjs';
import remarkWikilinks from './src/plugins/remark-wikilinks.mjs';

// https://astro.build/config
export default defineConfig({
	site: 'https://ssherun.github.io',
	// Astro 7 默认改用 JSX 空白规则，会吃掉行内元素之间的空格（比如日期与阅读时长
	// 中间那个「 · 」会被压成「·」）。保持 v6 的 HTML 规则。
	compressHTML: true,
	i18n: {
		defaultLocale: 'zh-CN',
		locales: ['zh-CN', 'en'],
		routing: {
			prefixDefaultLocale: false,
		},
	},
	integrations: [
		// 配色交给 global.css 里的 CSS 变量覆盖，亮/暗切换不必重绘；
		// 这里只用 base 主题定布局，字体必须与页面一致，否则节点宽度按错的字宽算。
		mermaid({
			theme: 'base',
			autoTheme: false,
			enableLog: false,
			mermaidConfig: {
				fontFamily: '"Sora", "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei UI", sans-serif',
				themeVariables: {
					fontSize: '15px',
					primaryColor: '#ecfeff',
					primaryBorderColor: '#67c6d8',
					primaryTextColor: '#1e293b',
					lineColor: '#94a3b8',
					tertiaryColor: '#f8fafc',
					pie1: '#0891b2',
					pie2: '#7c3aed',
					pie3: '#38bdf8',
					pie4: '#c084fc',
					pie5: '#14b8a6',
					pie6: '#f472b6',
					pie7: '#6366f1',
					pie8: '#94a3b8',
					pieOpacity: '0.9',
					pieStrokeWidth: '2px',
					pieOuterStrokeWidth: '0px',
					pieSectionTextColor: '#ffffff',
					pieSectionTextSize: '14px',
				},
				flowchart: { curve: 'basis', padding: 14, nodeSpacing: 36, rankSpacing: 44, htmlLabels: true, wrappingWidth: 280 },
				xyChart: { width: 640, height: 340, showDataLabel: true },
				sequence: { mirrorActors: false, actorMargin: 40, messageMargin: 32 },
			},
		}),
		mdx(),
		sitemap({
			filter: (page) => !page.includes('/notes/'),
			i18n: {
				defaultLocale: 'zh-CN',
				locales: {
					'zh-CN': 'zh-Hans',
					en: 'en',
				},
			},
			serialize(item) {
				const zh = item.links?.find((link) => link.lang === 'zh-Hans');
				if (zh && !item.links.some((link) => link.lang === 'x-default')) {
					item.links.push({ lang: 'x-default', url: zh.url });
				}
				return item;
			},
		}),
	],
	markdown: {
		// Astro 7 默认换成了 Sätteri，但知识图谱依赖 remark-wikilinks 解析 [[slug|title]]，
		// 所以继续走 unified 管线。要换 Sätteri 得先把这个插件移植成 MDAST 插件。
		processor: unified(),
		remarkPlugins: [remarkWikilinks, remarkFigureCaption, remarkTableWrapper],
	},
	vite: {
		plugins: [tailwindcss()],
	},
});
