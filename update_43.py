#!/usr/bin/env python3
"""43탄 코멧 전자레인지 찜기 3채널 발행 반영 (2026-12-15).

사용: python update_43.py [--youtube <shorts URL>]
  --youtube 를 주면 유튜브 발행분도 함께 반영한다. 없으면 틱톡·스레드만 반영.
"""
import json
import sys

P = 'data.json'
d = json.load(open(P, encoding='utf-8'))

yt_url = None
if '--youtube' in sys.argv:
    yt_url = sys.argv[sys.argv.index('--youtube') + 1]

PRODUCT = ('코멧 전자레인지 찜기 세트 그레이 550ml+1200ml · '
           '5,920원(정가 11,420원 48% 할인 · 웰컴백 쿠폰 1,000원 적용, 쿠폰 5일 남음) · '
           '상품평 12,838개 · 로켓배송 무료배송 · 12/16(수) 도착 · 12-15 07:43 실화면 확인')

new_contents = []

if yt_url:
    new_contents.append({
        "id": "youtube-43",
        "platform": "유튜브 쇼츠",
        "platform_key": "youtube",
        "kind": ("숏폼 · 0:28(28.67초 TTS 내레이션 10컷) · 아동용 아님 · 공개(12-15 09:1x) · "
                 "설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그(6초 인증 전이라 링크 클릭 불가) · "
                 "제휴링크+대가성 문구 댓글 등록(상단 고정은 전화번호 인증 한도로 불가) · " + PRODUCT),
        "title": "유튜브 ㊸ 계란찜에 냄비 꺼냈어요? | 전자레인지 찜기 550+1200 5,920원",
        "url": yt_url,
    })

new_contents.append({
    "id": "tiktok-43",
    "platform": "틱톡",
    "platform_key": "tiktok",
    "kind": ("숏폼 · 0:28 · 캡션에 훅·제품·가격·해시태그·대가성 문구 · 게시 직후 '콘텐츠 검토 중'에 "
             "공개범위가 '나만'으로 잡혀 '모두'로 재설정(08:24) · 제휴링크+대가성 문구 댓글 1건 등록 · " + PRODUCT),
    "title": "틱톡 ㊸ 계란찜에 냄비 꺼내지 마세요 🥚 전자레인지 찜기 550+1200, 5,920원",
    "url": "https://www.tiktok.com/@kkulpicklog/video/7719304553442610453",
})

new_contents.append({
    "id": "threads-43",
    "platform": "스레드",
    "platform_key": "threads",
    "kind": ("스레드 · 본문 1/1 게시(영상 첨부) + 2/2 대댓글에 제휴링크·대가성 문구(쿠팡 상품 카드 자동 첨부) · "
             "대댓글 URL https://www.threads.com/@kkulpicklog/post/Dg8p_MiH7ta · "
             "본문 342자(500자 한도, 500자 압축본) · 오전 스플래시 장애 뒤 재접속으로 마운트돼 게시 · " + PRODUCT),
    "title": "스레드 ㊸ 계란찜에 냄비 꺼내지 마세요 | 전자레인지 찜기 550+1200 5,920원",
    "url": "https://www.threads.com/@kkulpicklog/post/Dg8p3TigsjJ",
})

new_ids = {c['id'] for c in new_contents}
d['contents'] = [c for c in d['contents'] if c['id'] not in new_ids] + new_contents
total = len(d['contents'])

# 콘텐츠 목록에는 블로그 전체가 실려 있지 않아 직전 집계값(블로그 17·스레드 38·숏폼 91, 총 146)에서 증감시킨다.
blog = 17
threads = 38 + sum(1 for c in new_contents if c['platform_key'] == 'threads')
shorts = 91 + sum(1 for c in new_contents if c['platform_key'] in ('youtube', 'tiktok'))

yt_note = ('43탄은 12-15 08:2x~09:1x 유튜브·틱톡·스레드 발행' if yt_url
           else '43탄은 12-15 08:24 틱톡·08:40 스레드 발행, 유튜브는 미발행(Google 본인 인증 요구)')

for k in d['kpis']:
    if k['id'] == 'contents':
        k['value'] = str(total)
        k['sub'] = (f"블로그 {blog} · 스레드 {threads} · 숏폼 {shorts} (17·18탄 블로그 미발행 · "
                    "32탄은 도착일 12/23 변경으로 건너뜀 · 35·39·42탄은 운영자 직접 제작 10초 영상 그대로 · "
                    "41탄은 12-14 오전 유튜브·틱톡, 14:35 스레드 발행 · "
                    + yt_note + " — 43탄 코멧 전자레인지 찜기 5,920원)")

for m in d['content_mix']:
    if m['label'] == '블로그':
        m['value'] = blog
    elif m['label'] == '스레드':
        m['value'] = threads
    elif m['label'].startswith('숏폼'):
        m['value'] = shorts

for p in d['platform_status']:
    if p['name'].startswith('유튜브'):
        if yt_url:
            p['detail'] = ("12-15 09:1x 43탄 코멧 전자레인지 찜기 550+1200 세트 공개 업로드 — " + yt_url +
                           " · 아동용 아님 · 설명글에 제품·가격·스펙·단점·제휴링크·대가성 문구·해시태그"
                           "(6초 인증 전이라 링크 클릭 불가) · 제휴링크+대가성 문구 댓글 등록(상단 고정은 전화번호 인증 한도로 불가). "
                           "08:0x 구글 세션 만료로 5_billion@naver.com 재로그인 후 studio 웹앱 오류를 재접속으로 통과, "
                           "세부정보 입력 단계에서 Google 본인 인증(아이폰 Google 앱 승인) 요구를 받아 08:5x~09:1x 승인 뒤 게시. "
                           "채널 꿀픽로그(UC8oRaEHQqhnaTfu1Y0HSjzA). 맞춤 썸네일·댓글 상단 고정은 전화번호 인증 한도로 계속 불가.")
        else:
            p['detail'] = ("12-15 08:1x 43탄 업로드 시도 — 구글 세션 만료로 5_billion@naver.com 비밀번호 재로그인은 성공했고 "
                           "영상은 꿀픽로그 채널 스튜디오에 100% 업로드됐으나, 세부정보 입력 단계에서 Google '본인 인증'"
                           "(아이폰 Google 앱에서 '예'+숫자 탭)을 요구해 제목·설명·아동용 아님 설정과 게시가 막혀 있음. "
                           "인증은 사용자 폰 승인이 필요해 대기 중이며, 미승인 상태로 두면 공개 발행되지 않는다. "
                           "공개 채널 값(12-15 07:3x): 구독자 2명·공개 쇼츠 39개·누적 조회 10,014회.")
    elif p['name'] == '틱톡':
        p['detail'] = ("12-15 08:24 43탄 게시 — https://www.tiktok.com/@kkulpicklog/video/7719304553442610453 · "
                       "게시 직후 '콘텐츠 검토 중'/'나만'으로 잡혀 '모두'로 재설정 · 제휴링크+대가성 문구 댓글 1건 등록 · "
                       "5,920원(48% 할인)·로켓배송. 12-15 07:3x 기준 팔로워 2·좋아요 31·동영상 39개·누적 조회 3,826회.")
    elif p['name'] == '스레드':
        p['detail'] = ("12-15 08:40 43탄 게시 — 본문 https://www.threads.com/@kkulpicklog/post/Dg8p3TigsjJ (342자·영상 첨부) + "
                       "대댓글 https://www.threads.com/@kkulpicklog/post/Dg8p_MiH7ta (제휴링크·대가성 문구, 쿠팡 상품 카드 자동 첨부). "
                       "오전 08:2x threads.com 스플래시(흰 화면)에서 마운트되지 않아 두 번 재접속 후 08:38 정상 로드. "
                       "프로필·인사이트는 여전히 미렌더로 팔로워 수 미확인.")

d['checklist'] = [c for c in d['checklist'] if c['id'] != 'pub-43']
yt_task = ('43탄 코멧 전자레인지 찜기 3채널 발행 — 완료(12-15 08:24 틱톡 / 08:40 스레드 / 09:1x 유튜브)' if yt_url
           else '43탄 코멧 전자레인지 찜기 — 틱톡·스레드 발행 완료, 유튜브 미발행(Google 본인 인증 대기)')
d['checklist'].insert(0, {
    "id": "pub-43",
    "task": yt_task,
    "detail": ("틱톡 7719304553442610453('모두'로 재설정, 댓글 1) · "
               "스레드 Dg8p3TigsjJ + 대댓글 Dg8p_MiH7ta(쿠팡 상품 카드 첨부) · " +
               ("유튜브 " + yt_url + " · " if yt_url else "유튜브는 studio 업로드 100% 후 Google 본인 인증(아이폰 승인) 요구로 게시 보류 · ") +
               "제휴 단축 링크 https://link.coupang.com/a/jtPpHt0jvw. "
               "5,920원(정가 11,420원 48%·웰컴백 쿠폰 1,000원) · 상품평 12,838개 · 로켓배송 무료 · 12/16(수) 도착 — 원고·영상 자막 가격 일치."),
    "urgent": False,
    "done": bool(yt_url),
})

d['meta']['updated_at'] = '2026-12-15'
d['meta']['updated_label'] = '2026년 12월 15일 09:15 기준'
d['meta']['note'] = d['meta']['note'] + (
    " 12-15 08:24~08:40 43탄(코멧 전자레인지 찜기 세트 그레이 550ml+1200ml — 5,920원·정가 11,420원 48% 할인·"
    "상품평 12,838개·로켓배송 무료·12/16 도착) 틱톡·스레드 발행 — 틱톡 "
    "https://www.tiktok.com/@kkulpicklog/video/7719304553442610453 (게시 직후 '나만' → '모두'), "
    "스레드 https://www.threads.com/@kkulpicklog/post/Dg8p3TigsjJ + 대댓글 Dg8p_MiH7ta. "
    + ("유튜브 https://youtu.be/ 를 포함해 3채널 발행 완료. " if False else "") +
    ("유튜브 " + yt_url + " 공개 발행. " if yt_url else
     "유튜브는 꿀픽로그 채널에 업로드 100% 후 세부정보 단계에서 Google 본인 인증(아이폰 Google 앱 '예'+숫자) 요구로 게시 보류. ") +
    f"누적 콘텐츠 {total}건(블로그 {blog} · 스레드 {threads} · 숏폼 {shorts})."
)

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total contents:', total)
print('mix:', [(m['label'], m['value']) for m in d['content_mix']])
print('kpi contents:', [k['value'] for k in d['kpis'] if k['id'] == 'contents'])
print('checklist head:', d['checklist'][0]['id'], d['checklist'][0]['done'])
