# 기여하기 / Contributing

## 피드 추가

`feeds.yaml` 에 네 줄을 더해 PR 을 보내 주세요. 다른 파일은 고치지 않아도 됩니다(자동 생성).

```yaml
- name: 사이트 이름
  url: https://example.com/rss      # 피드 주소
  site: https://example.com         # 홈페이지
  category: tech                    # tech news economy gadget game auto public
  note: (선택) 짧은 참고 사항
```

- 로그인·결제 없이 열리는 공식 피드만 받습니다.
- 회사·매체·기관의 피드를 받습니다. 개인 블로그는 받지 않습니다.
- PR 검사에서 새 피드를 실제로 요청합니다. 해외 IP 를 막는 곳은 `unverified` 로 나오며 검사를 통과합니다.

## 고장 신고

이슈에 피드 이름과 겪은 증상을 적어 주세요.

## 개발

```bash
uv run pytest
uv run check.py --validate   # 형식 검사 (네트워크 없음)
uv run check.py --dry-run    # 전체 점검, 파일은 안 바꿈
```

English: add an entry to `feeds.yaml` and open a PR. Official, free-to-access feeds from companies, media and public bodies only.
