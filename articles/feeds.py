"""
한돈투데이 RSS 피드
- 최신 발행 기사 30건을 RSS 2.0 형식으로 제공
- /rss/ 경로로 서빙
"""
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Rss201rev2Feed
from django.utils.html import strip_tags
from .models import Article


class LatestArticlesFeed(Feed):
    feed_type = Rss201rev2Feed
    title = "한돈투데이 — 양돈 산업 뉴스"
    link = "/"
    description = "매일 발행되는 양돈 산업 전문 미디어. 국내·해외 양돈 뉴스를 매일 정리합니다."
    language = "ko"

    def items(self):
        return (
            Article.objects
            .filter(publish_status='published', published_at__isnull=False)
            .order_by('-published_at')[:30]
        )

    def item_title(self, item):
        return strip_tags(item.title)

    def item_description(self, item):
        text = item.deck or item.title
        return strip_tags(text)

    def item_link(self, item):
        return item.get_absolute_url()

    def item_pubdate(self, item):
        return item.published_at
