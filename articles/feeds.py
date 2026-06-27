"""
한돈투데이 RSS 피드
- 최신 발행 기사 30건을 RSS 2.0 형식으로 제공
- /rss/ 경로로 서빙
- 링크는 항상 https://handontoday.com 절대주소로 고정 (Cloud Run 내부주소 노출 방지)
"""
from django.contrib.syndication.views import Feed
from django.utils.feedgenerator import Rss201rev2Feed
from django.utils.html import strip_tags
from .models import Article

SITE_URL = "https://handontoday.com"


class LatestArticlesFeed(Feed):
    feed_type = Rss201rev2Feed
    title = "한돈투데이 — 양돈 산업 뉴스"
    description = "매일 발행되는 양돈 산업 전문 미디어. 국내·해외 양돈 뉴스를 매일 정리합니다."
    language = "ko"

    def link(self):
        return SITE_URL + "/"

    def feed_url(self):
        return SITE_URL + "/rss/"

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
        return SITE_URL + item.get_absolute_url()

    def item_pubdate(self, item):
        return item.published_at
