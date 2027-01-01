# korean-feeds

**Korean RSS/Atom feeds, checked every day.**

[한국어](README.md)

Korean sites drop or freeze their feeds without notice. Every feed here is requested once a day.

## Use it

Import [`feeds.opml`](feeds.opml) into your reader. It holds working (✅) and unverified (🌏) feeds. For programs, read [`feeds.yaml`](feeds.yaml) and [`status.json`](status.json) (keyed by feed URL).

## Legend

- **Status**: ✅ working · 💤 newest post older than 90 days · ∅ empty · ❌ gone (404/410) · 🌏 unverified. A feed must fail on 3 different days before its status gets worse.
- **Content**: `full text` when the median item has 1,000 characters or more, otherwise `summary`.
- **Notes**: `no dates` / `no timezone` mean you should not trust the feed's dates as-is. A missing timezone usually means Korea time (UTC+9).
- Checks run on GitHub Actions, outside Korea. A refused connection, timeout or server error is not counted as a failure, because the feed may work from Korea; it shows as 🌏. A dead feed can therefore stay 🌏.

## Feeds

<!-- feeds:start -->
**80 of 85 feeds working, 1 unverified**

### Tech

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [GeekNews](https://news.hada.io) | [RSS](https://news.hada.io/rss/news) | ✅ | summary |  |
| [요즘IT](https://yozm.wishket.com/magazine/) | [RSS](https://yozm.wishket.com/magazine/feed/) | ✅ | summary | no dates |
| [우아한형제들](https://techblog.woowahan.com) | [RSS](https://techblog.woowahan.com/feed/) | 🌏 unverified | full text |  |
| [토스](https://toss.tech) | [RSS](https://toss.tech/rss.xml) | ✅ | full text |  |
| [네이버 D2](https://d2.naver.com) | [RSS](https://d2.naver.com/d2.atom) | ✅ | full text |  |
| [카카오](https://tech.kakao.com) | [RSS](https://tech.kakao.com/feed/) | ✅ | summary |  |
| [카카오페이](https://tech.kakaopay.com) | [RSS](https://tech.kakaopay.com/rss) | ✅ | summary |  |
| [카카오뱅크](https://tech.kakaobank.com) | [RSS](https://tech.kakaobank.com/index.xml) | ✅ | summary |  |
| [LY Corporation (LINE)](https://techblog.lycorp.co.jp/ko) | [RSS](https://techblog.lycorp.co.jp/ko/feed/index.xml) | ✅ | summary |  |
| [당근](https://medium.com/daangn) | [RSS](https://medium.com/feed/daangn) | ✅ | full text |  |
| [뱅크샐러드](https://blog.banksalad.com) | [RSS](https://blog.banksalad.com/rss.xml) | ✅ | summary |  |
| [NHN Cloud](https://meetup.nhncloud.com) | [RSS](https://meetup.nhncloud.com/rss) | ✅ | full text |  |
| [kt cloud](https://tech.ktcloud.com) | [RSS](https://tech.ktcloud.com/rss) | ✅ | full text |  |
| [AWS 기술블로그](https://aws.amazon.com/ko/blogs/tech/) | [RSS](https://aws.amazon.com/ko/blogs/tech/feed/) | ✅ | full text |  |
| [하이퍼커넥트](https://hyperconnect.github.io) | [RSS](https://hyperconnect.github.io/feed.xml) | ✅ | full text |  |
| [왓챠](https://medium.com/watcha) | [RSS](https://medium.com/feed/watcha) | ✅ | full text |  |
| [데브시스터즈](https://tech.devsisters.com) | [RSS](https://tech.devsisters.com/rss.xml) | 💤 stale | full text |  |
| [여기어때](https://techblog.gccompany.co.kr) | [RSS](https://techblog.gccompany.co.kr/feed) | ✅ | full text |  |
| [무신사](https://medium.com/musinsa-tech) | [RSS](https://medium.com/feed/musinsa-tech) | ✅ | full text |  |
| [원티드랩](https://medium.com/wantedjobs) | [RSS](https://medium.com/feed/wantedjobs) | ✅ | full text |  |
| [SSG](https://medium.com/ssgtech) | [RSS](https://medium.com/feed/ssgtech) | ✅ | full text |  |
| [롯데ON](https://techblog.lotteon.com) | [RSS](https://techblog.lotteon.com/feed) | 💤 stale | full text |  |
| [버즈빌](https://tech.buzzvil.com) | [RSS](https://tech.buzzvil.com/index.xml) | ✅ | summary |  |
| [요기요](https://techblog.yogiyo.co.kr) | [RSS](https://techblog.yogiyo.co.kr/feed) | ✅ | full text |  |
| [올리브영](https://oliveyoung.tech) | [RSS](https://oliveyoung.tech/rss.xml) | ✅ | summary |  |
| [CJ온스타일](https://medium.com/cj-onstyle) | [RSS](https://medium.com/feed/cj-onstyle) | ✅ | full text |  |
| [마이리얼트립](https://medium.com/myrealtrip-product) | [RSS](https://medium.com/feed/myrealtrip-product) | 💤 stale | full text |  |
| [44BITS](https://www.44bits.io) | [RSS](https://www.44bits.io/ko/feed/all) | 💤 stale | summary |  |
| [파이토치 한국 사용자 모임](https://discuss.pytorch.kr) | [RSS](https://discuss.pytorch.kr/c/news/14.rss) | ✅ | full text |  |
| [구글 코리아 블로그](https://blog.google/intl/ko-kr/) | [RSS](https://blog.google/intl/ko-kr/rss/) | ✅ | summary |  |
| [ZDNet Korea](https://zdnet.co.kr) | [RSS](https://zdnet.co.kr/feed) | ✅ | full text |  |
| [ITWorld Korea](https://www.itworld.co.kr) | [RSS](https://www.itworld.co.kr/feed/) | ✅ | full text |  |
| [전자신문](https://www.etnews.com) | [RSS](https://rss.etnews.com/Section901.xml) | ✅ | summary |  |
| [블로터](https://www.bloter.net) | [RSS](https://www.bloter.net/rss/allArticle.xml) | ✅ | summary | no timezone |
| [AI타임스](https://www.aitimes.com) | [RSS](https://www.aitimes.com/rss/allArticle.xml) | ✅ | summary | no timezone |
| [바이라인네트워크](https://byline.network) | [RSS](https://byline.network/feed/) | ✅ | summary |  |
| [IT조선](https://it.chosun.com) | [RSS](https://it.chosun.com/rss/allArticle.xml) | ✅ | summary | no timezone |
| [한국경제 IT](https://www.hankyung.com/it) | [RSS](https://www.hankyung.com/feed/it) | ✅ | summary |  |

### News

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [연합뉴스](https://www.yna.co.kr) | [RSS](https://www.yna.co.kr/rss/news.xml) | ✅ | summary |  |
| [연합뉴스TV](https://www.yonhapnewstv.co.kr) | [RSS](https://www.yonhapnewstv.co.kr/browse/feed/) | ✅ | summary |  |
| [뉴시스 속보](https://www.newsis.com) | [RSS](https://www.newsis.com/RSS/sokbo.xml) | ✅ | full text |  |
| [SBS 뉴스](https://news.sbs.co.kr) | [RSS](https://news.sbs.co.kr/news/newsflashRssFeed.do?plink=RSSREADER) | ✅ | full text |  |
| [JTBC 속보](https://news.jtbc.co.kr) | [RSS](https://news-ex.jtbc.co.kr/v1/get/rss/newsflesh) | ✅ | summary |  |
| [조선일보](https://www.chosun.com) | [RSS](https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml) | ✅ | summary |  |
| [동아일보](https://www.donga.com) | [RSS](https://rss.donga.com/total.xml) | ✅ | summary |  |
| [경향신문](https://www.khan.co.kr) | [RSS](https://www.khan.co.kr/rss/rssdata/total_news.xml) | ✅ | summary |  |
| [한겨레](https://www.hani.co.kr) | [RSS](https://www.hani.co.kr/rss/) | ✅ | summary | no dates |
| [오마이뉴스](https://www.ohmynews.com) | [RSS](https://rss.ohmynews.com/rss/ohmynews.xml) | ✅ | full text |  |
| [프레시안](https://www.pressian.com) | [RSS](https://www.pressian.com/api/v3/site/rss/news) | ✅ | summary | no timezone |
| [노컷뉴스](https://www.nocutnews.co.kr) | [RSS](https://rss.nocutnews.co.kr/nocutnews.xml) | ✅ | summary |  |
| [BBC 코리아](https://www.bbc.com/korean) | [RSS](https://feeds.bbci.co.uk/korean/rss.xml) | ✅ | summary |  |

### Economy

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [연합뉴스 경제](https://www.yna.co.kr/economy) | [RSS](https://www.yna.co.kr/rss/economy.xml) | ✅ | summary |  |
| [연합인포맥스](https://news.einfomax.co.kr) | [RSS](https://news.einfomax.co.kr/rss/allArticle.xml) | ✅ | summary | no timezone |
| [한국경제](https://www.hankyung.com/economy) | [RSS](https://www.hankyung.com/feed/economy) | ✅ | summary |  |
| [한국경제 증권](https://www.hankyung.com/finance) | [RSS](https://www.hankyung.com/feed/finance) | ✅ | summary |  |
| [매일경제](https://www.mk.co.kr) | [RSS](https://www.mk.co.kr/rss/30000001/) | ✅ | summary |  |
| [매일경제 경제](https://www.mk.co.kr/news/economy/) | [RSS](https://www.mk.co.kr/rss/40300001/) | ✅ | summary |  |
| [서울경제](https://www.sedaily.com) | [RSS](https://www.sedaily.com/RSS/Economy) | ✅ | summary |  |
| [조선비즈](https://biz.chosun.com) | [RSS](https://biz.chosun.com/arc/outboundfeeds/rss/?outputType=xml) | ✅ | summary |  |
| [머니투데이](https://www.mt.co.kr) | [RSS](https://rss.mt.co.kr/mt_news.xml) | ✅ | summary |  |
| [이데일리](https://www.edaily.co.kr) | [RSS](https://rss.edaily.co.kr/edaily_news.xml) | ✅ | summary |  |
| [아시아경제](https://www.asiae.co.kr) | [RSS](https://www.asiae.co.kr/rss/all.htm) | ✅ | summary |  |
| [파이낸셜뉴스](https://www.fnnews.com) | [RSS](https://www.fnnews.com/rss/r20/fn_realnews_all.xml) | ✅ | summary | no dates |
| [SBS 경제](https://news.sbs.co.kr) | [RSS](https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=02&plink=RSSREADER) | ✅ | full text |  |

### Gadgets

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [삼성전자 뉴스룸](https://news.samsung.com/kr) | [RSS](https://news.samsung.com/kr/feed) | ✅ | full text |  |
| [애플 코리아 뉴스룸](https://www.apple.com/kr/newsroom/) | [RSS](https://www.apple.com/kr/newsroom/rss-feed.rss) | ✅ | summary |  |
| [SK하이닉스 뉴스룸](https://news.skhynix.co.kr) | [RSS](https://news.skhynix.co.kr/feed/) | ✅ | summary |  |
| [IT동아 리뷰](https://it.donga.com) | [RSS](https://it.donga.com/feeds/rss/review/) | ✅ | full text |  |

### Games

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [게임메카](https://www.gamemeca.com) | [RSS](https://www.gamemeca.com/rss.php) | ✅ | summary |  |
| [게임동아](https://game.donga.com) | [RSS](https://game.donga.com/feeds/rss/) | ✅ | full text |  |
| [게임플](https://www.gameple.co.kr) | [RSS](https://www.gameple.co.kr/rss/allArticle.xml) | ✅ | summary | no timezone |
| [게임인사이트](https://www.gameinsight.co.kr) | [RSS](https://www.gameinsight.co.kr/rss/allArticle.xml) | ✅ | summary | no timezone |
| [인벤](https://www.inven.co.kr) | [RSS](https://feeds.feedburner.com/inven) | ✅ | summary |  |
| [경향게임스](https://www.khgames.co.kr) | [RSS](https://www.khgames.co.kr/rss/allArticle.xml) | ✅ | summary | no timezone |

### Cars

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [모터그래프](https://www.motorgraph.com) | [RSS](https://www.motorgraph.com/rss/allArticle.xml) | ✅ | summary | no timezone |

### Public sector

| Name | Feed | Status | Content | Notes |
|---|---|---|---|---|
| [기획재정부 보도자료](https://www.moef.go.kr) | [RSS](https://www.moef.go.kr/com/detailRssTagService.do?bbsId=MOSFBBS_000000000028) | ✅ | summary | no timezone |
| [과학기술정보통신부 보도자료](https://www.msit.go.kr) | [RSS](https://www.msit.go.kr/user/rss/rss.do?bbsSeqNo=94) | ✅ | summary | no timezone |
| [보건복지부 보도자료](https://www.mohw.go.kr) | [RSS](https://www.mohw.go.kr/rss/board.es?mid=a10503000000&bid=0027) | ✅ | full text |  |
| [국토교통부 보도자료](https://www.molit.go.kr) | [RSS](https://www.molit.go.kr/dev/board/board_rss.jsp?rss_id=NEWS) | ✅ | summary |  |
| [식품의약품안전처 보도자료](https://www.mfds.go.kr) | [RSS](https://www.mfds.go.kr/www/rss/brd.do?brdId=ntc0021) | ✅ | summary |  |
| [국가데이터처 보도자료](https://www.mods.go.kr) | [RSS](https://www.mods.go.kr/board.es?mid=a10301010000&bid=a103010100&act=rss) | ✅ | summary | no timezone |
| [한국은행 보도자료](https://www.bok.or.kr) | [RSS](https://www.bok.or.kr/portal/bbs/P0000559/news.rss) | ✅ | summary |  |
| [한국은행 블로그](https://www.bok.or.kr) | [RSS](https://www.bok.or.kr/portal/bbs/B0000347/news.rss) | ✅ | full text |  |
| [KISA 보호나라 보안공지](https://www.boho.or.kr) | [RSS](https://www.boho.or.kr/kr/rss.do?bbsId=B0000133) | ✅ | summary | no timezone |
| [서울시 행정](https://news.seoul.go.kr/gov/) | [RSS](https://news.seoul.go.kr/gov/feed) | ✅ | summary | no timezone |
<!-- feeds:end -->

Feeds left out, with reasons (in Korean): [`dead.yaml`](dead.yaml).

## Rights

Only feed **addresses** are collected; no article titles or text are stored. Posts belong to their publishers. Publishers can ask for removal in an issue.

Code is [MIT](LICENSE); list data (`feeds.yaml`, `dead.yaml`, `status.json`, `feeds.opml`) is [CC0](LICENSE-DATA). See [CONTRIBUTING.md](CONTRIBUTING.md).
