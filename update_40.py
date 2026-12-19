#!/usr/bin/env python3
"""40탄 데오람 발세척 매트 풋브러쉬 발행 반영 (2026-12-19).

사용: python3 update_40.py [--youtube [URL]]
  --youtube 를 주면 유튜브 발행분까지 3채널로 반영한다(기본 URL https://youtube.com/shorts/HsYTD5D0zZE).
  없으면 틱톡·스레드만(2채널) 반영.

가격은 4,900원(정가 21,900원 · 77% 할인) — 12-13 쿠팡 실화면 확인값이 12-19
가격추적 4곳(lowestprice·지금사·로우차트·역대가)에서도 변동 없음으로 교차 확인됐고,
상품평은 590개 → 607개(12-19 로우차트), 도착일은 지난 날짜('12/14') 대신 '내일 도착'으로
카드·블로그 이미지·쇼츠 자막·TTS를 재렌더한 뒤 발행한 값이다.
"""
import json
import sys

P = 'data.json'
d = json.load(open(P, encoding='utf-8'))
with_yt = '--youtube' in sys.argv
yt_url = 'https://youtube.com/shorts/HsYTD5D0zZE'
if with_yt:
    i = sys.argv.index('--youtube')
    if i + 1 < len(sys.argv) and sys.argv[i + 1].startswith('http'):
        yt_url = sys.argv[i + 1]

PRODUCT = ('데오람 발세척 발씻는 매트 풋브러쉬, 1개, 1개입, 그레이 · '
           '4,900원(정가 21,900원 · 77% 할인) · 상품평 607개 · '
           '로켓배송 · 내일 도착(19,800원 미만 배송비 별도) · '
           '12-13 쿠팡 실화면 확인가 + 12-19 가격추적 4곳(lowestprice·지금사·로우차트·역대가) 4,900원 교차 확인')

new_contents = []
if with_yt:
    new_contents.append({
        "id": "youtube-40",
        "platform": "유튜브 쇼츠",
        "platform_key": "youtube",
        "kind": ("숏폼 · 0:31(31.40초 TTS 내레이션 10컷) · 아동용 아님 · 공개 · "
                 "설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그(6초 인증 전이라 링크 클릭 불가) · " + PRODUCT),
        "title": "유튜브 ㊵ 발 씻을 때 허리 굽힘? | 발세척 매트 풋브러쉬 4,900원",
        "url": yt_url,
    })

new_contents += [
    {
        "id": "tiktok-40",
        "platform": "틱톡",
        "platform_key": "tiktok",
        "kind": ("숏폼 · 0:31 · 캡션에 훅·제품·가격·해시태그·대가성 문구·프로필 링크 안내 · 공개범위 '모두'로 게시 확인 · "
                 "댓글에 제휴링크+대가성 문구 등록(쿠팡 상품 카드 자동 첨부) · " + PRODUCT),
        "title": "틱톡 ㊵ 발 씻을 때 허리 굽히는 사람 보세요 🦶 4,900원 발세척 매트 풋브러쉬",
        "url": "https://www.tiktok.com/@kkulpicklog/video/7720800906123513109",
    },
    {
        "id": "threads-40",
        "platform": "스레드",
        "platform_key": "threads",
        "kind": ("스레드 · 본문 1/1 게시(영상 첨부, 422자 압축본) + 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
                 "대댓글 https://www.threads.com/@kkulpicklog/post/DhHBjmIH6Nn · " + PRODUCT),
        "title": "스레드 ㊵ 발 씻을 때 허리 굽히는 사람 보세요 | 발세척 매트 풋브러쉬 4,900원",
        "url": "https://www.threads.com/@kkulpicklog/post/DhHBbgzAg0C",
    },
]

new_ids = {c['id'] for c in new_contents}
d['contents'] = [c for c in d['contents'] if c['id'] not in new_ids] + new_contents
total = len(d['contents'])

# 콘텐츠 목록에 블로그 전체가 실려 있지 않아 직전 집계(블로그 17 · 스레드 40 · 숏폼 94, 총 151)에서 증감시킨다.
blog = 17
threads = 40 + sum(1 for c in new_contents if c['platform_key'] == 'threads')
shorts = 94 + sum(1 for c in new_contents if c['platform_key'] in ('youtube', 'tiktok'))

yt_tail = (" · 40탄은 12-19 유튜브·틱톡·스레드 발행 — 데오람 발세척 매트 4,900원" if with_yt
           else " · 40탄은 12-19 틱톡·스레드 발행(유튜브는 업로드가 35%까지 갔다가 28%로 되돌아가 정체돼 미발행) — 데오람 발세척 매트 4,900원")

for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = str(total)
        k['sub'] = (f"블로그 {blog} · 스레드 {threads} · 숏폼 {shorts} (17·18탄 블로그 미발행 · "
                    "32탄은 도착일 12/23 변경으로 건너뜀 · 35·39·42탄은 운영자 직접 제작 10초 영상 그대로 · "
                    "41탄은 12-14 오전 유튜브·틱톡, 14:35 스레드 발행 · "
                    "43탄은 12-15 08:2x~09:1x 유튜브·틱톡·스레드 발행 · "
                    "44탄은 12-18 10:22 틱톡·10:3x 스레드 발행(유튜브는 업로드 13%에서 멈춰 미발행)" + yt_tail + ")")

for m in d['content_mix']:
    if m['label'] == '블로그':
        m['value'] = blog
    elif m['label'] == '스레드':
        m['value'] = threads
    elif m['label'].startswith('숏폼'):
        m['value'] = shorts

for p in d['platform_status']:
    if p['name'].startswith('유튜브'):
        if with_yt:
            p['detail'] = ("12-19 40탄 데오람 발세척 매트 풋브러쉬 공개 업로드 — " + yt_url + " · "
                           "아동용 아님 · 설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그(6초 인증 전이라 링크 클릭 불가). "
                           "채널 꿀픽로그(UC8oRaEHQqhnaTfu1Y0HSjzA) 확인 후 업로드. ")
        else:
            p['detail'] = ("12-19 40탄 업로드 2회 시도 — 꿀픽로그 채널(UC8oRaEHQqhnaTfu1Y0HSjzA) 스튜디오에서 "
                           "1차 9% 정지(약 4분+ 그대로), 2차는 9→11→14→17%로 아주 느리게만 올라가다 정체돼 발행하지 못했다. "
                           "같은 시간 틱톡·스레드는 정상 게시. 제목·설명·아동용 아님 설정값은 work/kkulpicklog-40/copy/shorts40.md 에 그대로 있다. ")
    elif p['name'] == '틱톡':
        p['detail'] = ("12-19 09:10 40탄 게시 — https://www.tiktok.com/@kkulpicklog/video/7720800906123513109 · "
                       "업로드 직후 '나만'으로 잡혀 '모두'로 전환 확인 · 캡션에 가격·해시태그·대가성 문구·프로필 링크 안내. "
                       "영상 페이지에서 댓글 1건(제휴링크+대가성 문구) 등록 — 쿠팡 상품 카드 자동 첨부.")
    elif p['name'] == '스레드':
        p['detail'] = ("12-19 09:2x 40탄 게시 — 본문 https://www.threads.com/@kkulpicklog/post/DhHBbgzAg0C (422자·영상 첨부) + "
                       "대댓글 https://www.threads.com/@kkulpicklog/post/DhHBjmIH6Nn (제휴링크·대가성 문구, 쿠팡 상품 카드 자동 첨부). "
                       "줄바꿈·불릿 그대로 게시됨.")

d['checklist'] = [c for c in d['checklist'] if c['id'] not in ('pub-40-price', 'pub-40')]
yt_task = ("40탄 데오람 발세척 매트 풋브러쉬 3채널 발행 — 완료(12-19)" if with_yt
           else "40탄 데오람 발세척 매트 — 틱톡·스레드 발행 완료, 유튜브 미발행(업로드 정체)")
d['checklist'].insert(0, {
    "id": "pub-40",
    "task": yt_task,
    "detail": ("틱톡 https://www.tiktok.com/@kkulpicklog/video/7720800906123513109('모두', 댓글 1) · "
               "스레드 DhHBbgzAg0C + 대댓글 DhHBjmIH6Nn(쿠팡 상품 카드) · " +
               ("유튜브 " + yt_url + "(공개·아동용 아님) · " if with_yt
                else "유튜브는 스튜디오 업로드가 1차 9% 정지·2차 35%→28% 되돌아간 뒤 정체돼 미발행(제목·설명 준비 완료) · ") +
               "제휴 단축 링크 https://link.coupang.com/a/jqWTa8on6W. "
               "4,900원(정가 21,900원·77% 할인) · 상품평 607개 · 로켓배송·내일 도착·19,800원 미만 배송비 별도 — "
               "지난 도착일 '12/14'를 '내일 도착'으로 바꾸고 상품평 590→607개로 카드·블로그 이미지·쇼츠 자막·TTS를 재렌더해 발행. "
               "쿠팡 상품 페이지가 이 환경에서 403으로 막혀 12-19 가격추적 4곳(lowestprice·지금사·로우차트·역대가)에서 4,900원 변동 없음을 교차 확인."),
    "urgent": not with_yt,
    "done": with_yt,
})

d.setdefault('meta', {})
d['meta']['updated_at'] = '2026-12-19'
d['meta']['updated_label'] = '2026년 12월 19일 09:00 기준'
d['meta']['note'] = d['meta']['note'] + (
    " 12-19 09:1x~09:3x 40탄(데오람 발세척 매트 풋브러쉬 — 4,900원·정가 21,900원·77% 할인·상품평 607개·로켓배송 내일 도착) "
    "틱톡 https://www.tiktok.com/@kkulpicklog/video/7720800906123513109, "
    "스레드 https://www.threads.com/@kkulpicklog/post/DhHBbgzAg0C + 대댓글 DhHBjmIH6Nn 발행. "
    + ("유튜브 " + yt_url + " 공개 발행. " if with_yt
       else "유튜브는 스튜디오 업로드가 1차 9% 정지·2차 35%→28% 되돌아간 뒤 정체돼 미발행(제목·설명·아동용 아님 설정값 준비됨). ")
    + f"누적 콘텐츠 {total}건(블로그 {blog} · 스레드 {threads} · 숏폼 {shorts})."
)

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total contents:', total)
print('mix:', [(m['label'], m['value']) for m in d['content_mix']])
print('kpi contents:', [k['value'] for k in d['kpis'] if k['id'] == 'contents'])
print('checklist head:', d['checklist'][0]['id'], d['checklist'][0]['done'])
