# korean-feeds

**매일 자동으로 점검하는 한국 RSS/Atom 피드 목록입니다.**

[English](README.en.md)

한국 사이트의 RSS 는 예고 없이 사라지거나 갱신이 멈춥니다. 이 목록은 하루 한 번 모든 피드를 요청해 지금 되는지 확인합니다.

## 바로 쓰기

[`feeds.opml`](feeds.opml) 을 내려받아 RSS 리더에서 가져오기(Import) 하세요. 정상(✅)과 자동 확인 불가(🌏) 피드가 들어 있습니다.

프로그램에서 쓰려면 [`feeds.yaml`](feeds.yaml)(목록)과 [`status.json`](status.json)(점검 결과, 피드 URL 이 키)을 읽으세요.

## 읽는 법

- **상태**: ✅ 정상 · 💤 마지막 글이 90일 넘음 · ∅ 빈 피드 · ❌ 없어짐(404·410) · 🌏 자동 확인 불가. 일시 장애를 거르기 위해 서로 다른 3일 연속 실패해야 나빠진 상태로 바뀝니다.
- **본문**: 피드 항목의 글자 수 중앙값이 1,000자 이상이면 `전문`, 아니면 `요약`.
- **비고**: `날짜 없음`·`시간대 없음`은 피드의 날짜를 그대로 믿으면 안 된다는 뜻입니다. 시간대가 없으면 대개 한국 시간인데 UTC 로 읽혀 9시간 어긋납니다.
- 점검은 GitHub Actions(해외 IP)에서 돌아갑니다. 접속 거부·시간 초과·서버 오류는 국내에서는 될 수 있으므로 실패로 치지 않고 🌏 로 표시합니다. 실제로 죽었더라도 🌏 로 남을 수 있습니다.

## 목록

<!-- feeds:start -->
**85개 중 80개 정상, 1개 자동 확인 불가**

### 기술

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [GeekNews](https://news.hada.io) | [RSS](https://news.hada.io/rss/news) | ✅ | 요약 |  |
| [요즘IT](https://yozm.wishket.com/magazine/) | [RSS](https://yozm.wishket.com/magazine/feed/) | ✅ | 요약 | 날짜 없음, 국내에서는 되지만 GitHub Actions 에서 실패 |
| [우아한형제들](https://techblog.woowahan.com) | [RSS](https://techblog.woowahan.com/feed/) | 🌏 자동 확인 불가 | 전문 | 국내에서는 되지만 GitHub Actions 에서 실패 |
| [토스](https://toss.tech) | [RSS](https://toss.tech/rss.xml) | ✅ | 전문 |  |
| [네이버 D2](https://d2.naver.com) | [RSS](https://d2.naver.com/d2.atom) | ✅ | 전문 |  |
| [카카오](https://tech.kakao.com) | [RSS](https://tech.kakao.com/feed/) | ✅ | 요약 |  |
| [카카오페이](https://tech.kakaopay.com) | [RSS](https://tech.kakaopay.com/rss) | ✅ | 요약 |  |
| [카카오뱅크](https://tech.kakaobank.com) | [RSS](https://tech.kakaobank.com/index.xml) | ✅ | 요약 |  |
| [LY Corporation (LINE)](https://techblog.lycorp.co.jp/ko) | [RSS](https://techblog.lycorp.co.jp/ko/feed/index.xml) | ✅ | 요약 |  |
| [당근](https://medium.com/daangn) | [RSS](https://medium.com/feed/daangn) | ✅ | 전문 |  |
| [뱅크샐러드](https://blog.banksalad.com) | [RSS](https://blog.banksalad.com/rss.xml) | ✅ | 요약 |  |
| [NHN Cloud](https://meetup.nhncloud.com) | [RSS](https://meetup.nhncloud.com/rss) | ✅ | 전문 |  |
| [kt cloud](https://tech.ktcloud.com) | [RSS](https://tech.ktcloud.com/rss) | ✅ | 전문 |  |
| [AWS 기술블로그](https://aws.amazon.com/ko/blogs/tech/) | [RSS](https://aws.amazon.com/ko/blogs/tech/feed/) | ✅ | 전문 |  |
| [하이퍼커넥트](https://hyperconnect.github.io) | [RSS](https://hyperconnect.github.io/feed.xml) | ✅ | 전문 |  |
| [왓챠](https://medium.com/watcha) | [RSS](https://medium.com/feed/watcha) | ✅ | 전문 |  |
| [데브시스터즈](https://tech.devsisters.com) | [RSS](https://tech.devsisters.com/rss.xml) | 💤 갱신 멈춤 | 전문 |  |
| [여기어때](https://techblog.gccompany.co.kr) | [RSS](https://techblog.gccompany.co.kr/feed) | ✅ | 전문 |  |
| [무신사](https://medium.com/musinsa-tech) | [RSS](https://medium.com/feed/musinsa-tech) | ✅ | 전문 |  |
| [원티드랩](https://medium.com/wantedjobs) | [RSS](https://medium.com/feed/wantedjobs) | ✅ | 전문 |  |
| [SSG](https://medium.com/ssgtech) | [RSS](https://medium.com/feed/ssgtech) | ✅ | 전문 |  |
| [롯데ON](https://techblog.lotteon.com) | [RSS](https://techblog.lotteon.com/feed) | 💤 갱신 멈춤 | 전문 |  |
| [버즈빌](https://tech.buzzvil.com) | [RSS](https://tech.buzzvil.com/index.xml) | ✅ | 요약 |  |
| [요기요](https://techblog.yogiyo.co.kr) | [RSS](https://techblog.yogiyo.co.kr/feed) | ✅ | 전문 |  |
| [올리브영](https://oliveyoung.tech) | [RSS](https://oliveyoung.tech/rss.xml) | ✅ | 요약 |  |
| [CJ온스타일](https://medium.com/cj-onstyle) | [RSS](https://medium.com/feed/cj-onstyle) | ✅ | 전문 |  |
| [마이리얼트립](https://medium.com/myrealtrip-product) | [RSS](https://medium.com/feed/myrealtrip-product) | 💤 갱신 멈춤 | 전문 |  |
| [44BITS](https://www.44bits.io) | [RSS](https://www.44bits.io/ko/feed/all) | 💤 갱신 멈춤 | 요약 |  |
| [파이토치 한국 사용자 모임](https://discuss.pytorch.kr) | [RSS](https://discuss.pytorch.kr/c/news/14.rss) | ✅ | 전문 |  |
| [구글 코리아 블로그](https://blog.google/intl/ko-kr/) | [RSS](https://blog.google/intl/ko-kr/rss/) | ✅ | 요약 |  |
| [ZDNet Korea](https://zdnet.co.kr) | [RSS](https://zdnet.co.kr/feed) | ✅ | 전문 |  |
| [ITWorld Korea](https://www.itworld.co.kr) | [RSS](https://www.itworld.co.kr/feed/) | ✅ | 전문 |  |
| [전자신문](https://www.etnews.com) | [RSS](https://rss.etnews.com/Section901.xml) | ✅ | 요약 |  |
| [블로터](https://www.bloter.net) | [RSS](https://www.bloter.net/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [AI타임스](https://www.aitimes.com) | [RSS](https://www.aitimes.com/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [바이라인네트워크](https://byline.network) | [RSS](https://byline.network/feed/) | ✅ | 요약 |  |
| [IT조선](https://it.chosun.com) | [RSS](https://it.chosun.com/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [한국경제 IT](https://www.hankyung.com/it) | [RSS](https://www.hankyung.com/feed/it) | ✅ | 요약 |  |

### 뉴스

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [연합뉴스](https://www.yna.co.kr) | [RSS](https://www.yna.co.kr/rss/news.xml) | ✅ | 요약 |  |
| [연합뉴스TV](https://www.yonhapnewstv.co.kr) | [RSS](https://www.yonhapnewstv.co.kr/browse/feed/) | ✅ | 요약 |  |
| [뉴시스 속보](https://www.newsis.com) | [RSS](https://www.newsis.com/RSS/sokbo.xml) | ✅ | 전문 |  |
| [SBS 뉴스](https://news.sbs.co.kr) | [RSS](https://news.sbs.co.kr/news/newsflashRssFeed.do?plink=RSSREADER) | ✅ | 전문 |  |
| [JTBC 속보](https://news.jtbc.co.kr) | [RSS](https://news-ex.jtbc.co.kr/v1/get/rss/newsflesh) | ✅ | 요약 |  |
| [조선일보](https://www.chosun.com) | [RSS](https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml) | ✅ | 요약 |  |
| [동아일보](https://www.donga.com) | [RSS](https://rss.donga.com/total.xml) | ✅ | 요약 |  |
| [경향신문](https://www.khan.co.kr) | [RSS](https://www.khan.co.kr/rss/rssdata/total_news.xml) | ✅ | 요약 |  |
| [한겨레](https://www.hani.co.kr) | [RSS](https://www.hani.co.kr/rss/) | ✅ | 요약 | 날짜 없음 |
| [오마이뉴스](https://www.ohmynews.com) | [RSS](https://rss.ohmynews.com/rss/ohmynews.xml) | ✅ | 전문 |  |
| [프레시안](https://www.pressian.com) | [RSS](https://www.pressian.com/api/v3/site/rss/news) | ✅ | 요약 | 시간대 없음 |
| [노컷뉴스](https://www.nocutnews.co.kr) | [RSS](https://rss.nocutnews.co.kr/nocutnews.xml) | ✅ | 요약 |  |
| [BBC 코리아](https://www.bbc.com/korean) | [RSS](https://feeds.bbci.co.uk/korean/rss.xml) | ✅ | 요약 |  |

### 경제

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [연합뉴스 경제](https://www.yna.co.kr/economy) | [RSS](https://www.yna.co.kr/rss/economy.xml) | ✅ | 요약 |  |
| [연합인포맥스](https://news.einfomax.co.kr) | [RSS](https://news.einfomax.co.kr/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [한국경제](https://www.hankyung.com/economy) | [RSS](https://www.hankyung.com/feed/economy) | ✅ | 요약 |  |
| [한국경제 증권](https://www.hankyung.com/finance) | [RSS](https://www.hankyung.com/feed/finance) | ✅ | 요약 |  |
| [매일경제](https://www.mk.co.kr) | [RSS](https://www.mk.co.kr/rss/30000001/) | ✅ | 요약 |  |
| [매일경제 경제](https://www.mk.co.kr/news/economy/) | [RSS](https://www.mk.co.kr/rss/40300001/) | ✅ | 요약 |  |
| [서울경제](https://www.sedaily.com) | [RSS](https://www.sedaily.com/RSS/Economy) | ✅ | 요약 |  |
| [조선비즈](https://biz.chosun.com) | [RSS](https://biz.chosun.com/arc/outboundfeeds/rss/?outputType=xml) | ✅ | 요약 | 일본어 기사 섞임 |
| [머니투데이](https://www.mt.co.kr) | [RSS](https://rss.mt.co.kr/mt_news.xml) | ✅ | 요약 |  |
| [이데일리](https://www.edaily.co.kr) | [RSS](https://rss.edaily.co.kr/edaily_news.xml) | ✅ | 요약 |  |
| [아시아경제](https://www.asiae.co.kr) | [RSS](https://www.asiae.co.kr/rss/all.htm) | ✅ | 요약 |  |
| [파이낸셜뉴스](https://www.fnnews.com) | [RSS](https://www.fnnews.com/rss/r20/fn_realnews_all.xml) | ✅ | 요약 | 날짜 없음 |
| [SBS 경제](https://news.sbs.co.kr) | [RSS](https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=02&plink=RSSREADER) | ✅ | 전문 |  |

### 전자기기

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [삼성전자 뉴스룸](https://news.samsung.com/kr) | [RSS](https://news.samsung.com/kr/feed) | ✅ | 전문 |  |
| [애플 코리아 뉴스룸](https://www.apple.com/kr/newsroom/) | [RSS](https://www.apple.com/kr/newsroom/rss-feed.rss) | ✅ | 요약 |  |
| [SK하이닉스 뉴스룸](https://news.skhynix.co.kr) | [RSS](https://news.skhynix.co.kr/feed/) | ✅ | 요약 | 국내에서는 되지만 GitHub Actions 에서 실패 |
| [IT동아 리뷰](https://it.donga.com) | [RSS](https://it.donga.com/feeds/rss/review/) | ✅ | 전문 |  |

### 게임

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [게임메카](https://www.gamemeca.com) | [RSS](https://www.gamemeca.com/rss.php) | ✅ | 요약 |  |
| [게임동아](https://game.donga.com) | [RSS](https://game.donga.com/feeds/rss/) | ✅ | 전문 |  |
| [게임플](https://www.gameple.co.kr) | [RSS](https://www.gameple.co.kr/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [게임인사이트](https://www.gameinsight.co.kr) | [RSS](https://www.gameinsight.co.kr/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |
| [인벤](https://www.inven.co.kr) | [RSS](https://feeds.feedburner.com/inven) | ✅ | 요약 |  |
| [경향게임스](https://www.khgames.co.kr) | [RSS](https://www.khgames.co.kr/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |

### 자동차

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [모터그래프](https://www.motorgraph.com) | [RSS](https://www.motorgraph.com/rss/allArticle.xml) | ✅ | 요약 | 시간대 없음 |

### 공공기관

| 이름 | RSS | 상태 | 본문 | 비고 |
|---|---|---|---|---|
| [기획재정부 보도자료](https://www.moef.go.kr) | [RSS](https://www.moef.go.kr/com/detailRssTagService.do?bbsId=MOSFBBS_000000000028) | ✅ | 요약 | 시간대 없음 |
| [과학기술정보통신부 보도자료](https://www.msit.go.kr) | [RSS](https://www.msit.go.kr/user/rss/rss.do?bbsSeqNo=94) | ✅ | 요약 | 시간대 없음 |
| [보건복지부 보도자료](https://www.mohw.go.kr) | [RSS](https://www.mohw.go.kr/rss/board.es?mid=a10503000000&bid=0027) | ✅ | 전문 |  |
| [국토교통부 보도자료](https://www.molit.go.kr) | [RSS](https://www.molit.go.kr/dev/board/board_rss.jsp?rss_id=NEWS) | ✅ | 요약 |  |
| [식품의약품안전처 보도자료](https://www.mfds.go.kr) | [RSS](https://www.mfds.go.kr/www/rss/brd.do?brdId=ntc0021) | ✅ | 요약 |  |
| [국가데이터처 보도자료](https://www.mods.go.kr) | [RSS](https://www.mods.go.kr/board.es?mid=a10301010000&bid=a103010100&act=rss) | ✅ | 요약 | 시간대 없음 |
| [한국은행 보도자료](https://www.bok.or.kr) | [RSS](https://www.bok.or.kr/portal/bbs/P0000559/news.rss) | ✅ | 요약 |  |
| [한국은행 블로그](https://www.bok.or.kr) | [RSS](https://www.bok.or.kr/portal/bbs/B0000347/news.rss) | ✅ | 전문 |  |
| [KISA 보호나라 보안공지](https://www.boho.or.kr) | [RSS](https://www.boho.or.kr/kr/rss.do?bbsId=B0000133) | ✅ | 요약 | 시간대 없음 |
| [서울시 행정](https://news.seoul.go.kr/gov/) | [RSS](https://news.seoul.go.kr/gov/feed) | ✅ | 요약 | 시간대 없음 |
<!-- feeds:end -->

안 쓰는 피드와 이유는 [`dead.yaml`](dead.yaml) 에 있습니다.

## 저작권과 사용

이 저장소는 피드 **주소**만 모읍니다. 기사 제목과 본문은 저장하지 않습니다. 각 피드의 글은 해당 발행처에 저작권이 있고, 이용 조건은 발행처를 따릅니다. 목록에서 빼 달라는 발행처의 요청은 이슈로 받습니다.

코드는 [MIT](LICENSE), 목록 데이터(`feeds.yaml`, `dead.yaml`, `status.json`, `feeds.opml`)는 [CC0](LICENSE-DATA) 입니다.

기여 방법은 [CONTRIBUTING.md](CONTRIBUTING.md) 를 보세요.
