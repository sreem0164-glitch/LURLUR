# Meta Business Suite 조작 절차 (Claude in Chrome 기준)

브라우저 자동화 도구(Claude in Chrome 확장 등)로 사용자의 로그인된 크롬에서 진행한다. 로그인·비밀번호는 사용자가 직접.
여러 동작은 batch로 묶되, **파일 업로드(file_upload)는 단독 호출**만 된다.
확장 연결이 끊기면(“extension is not connected”) 재시도하지 말고 사용자에게: 컴퓨터 깨어 있음 / 크롬 열림 / 확장이 같은 claude.ai 계정·조직으로 로그인 — 확인 요청. 끊기기 직전 동작의 결과는 [모름]으로 두고 재연결 후 목록에서 확인한다(중복 예약 금지).

## URL
- 릴스 작성: `https://business.facebook.com/latest/reels_composer?business_id=970296031295658&asset_id={ASSET}`
- 예약 목록: `https://business.facebook.com/latest/posts/scheduled_posts?business_id=970296031295658&asset_id={ASSET}`
- 게시됨 목록: `https://business.facebook.com/latest/posts/published_posts?business_id=970296031295658&asset_id={ASSET}`
- 자동화 목록: `https://business.facebook.com/latest/inbox/automated_responses?business_id=970296031295658&asset_id={ASSET}`
- 댓글→DM 자동화 새로 만들기: 위 URL + `&automation_template=comment_to_inbox_v2`

작성 화면에 업로드한 채 다른 곳으로 이동하면 "Leave site?" → 강제 이동하면 초안 사라짐(예약 안 된 것).

## A. 대량 문구를 페이지에 싣기 (window.name 로더)
캡션·DM 원문을 매번 타이핑으로 넘기기 길 때, JSON 파일을 페이지에 올려 `window.name`에 저장한다(같은 탭·같은 사이트 이동 동안 유지).
```js
const i=document.createElement('input');i.type='file';i.setAttribute('aria-label','caps loader claude');
i.style.cssText='position:fixed;top:0;left:0;z-index:99999';
i.onchange=()=>{const r=new FileReader();r.onload=()=>{let o={};try{o=JSON.parse(window.name||'{}')}catch(e){};
Object.assign(o,JSON.parse(r.result));window.name=JSON.stringify(o);document.title='CAPS '+Object.keys(o).length};
r.readAsText(i.files[0])};document.body.appendChild(i);
```
→ find "caps loader claude" → file_upload(JSON) → 제목이 "CAPS n"이면 성공 → 로더 input 제거.
JSON 키: 영상 ID(캡션), `DM_{ID}`(DM 본문).

## B. 릴스 예약
1. 작성 URL 이동(필요 시 force), 15초 대기.
2. 파일 선택창 가로채기 + 위치 확인 + 동영상 추가:
```js
const P=HTMLInputElement.prototype;if(!P.__c){P.__c=P.click;P.click=function(){if(this.type==='file'){
this.setAttribute('aria-label','file input claude');if(!this.isConnected){this.style.display='none';document.body.appendChild(this)}return}
return P.__c.call(this)}};
const cb=document.querySelector('[role=combobox]').innerText;if(cb.includes(','))throw new Error('FB 체크됨 '+cb);
[...document.querySelectorAll('[role=button],button')].find(b=>b.innerText.trim()==='동영상 추가').click();
```
   - 청눈: 먼저 게시할 위치 콤보박스 클릭 → 목록의 "청눈"(FB 페이지) 행 클릭으로 해제 → Esc → 콤보 텍스트에 쉼표 없고 chungnun1만 있는지 확인.
3. find "file input claude" → file_upload(mp4) → 9~10초 대기 → 본문에 `100%`와 `{ID}.mp4`가 보이는지 확인.
4. **캡션 입력 — 반드시 실제 키 입력.** 캡션 편집기(contenteditable, 1개여야 함)를 클릭 → computer.type 으로 캡션 입력(줄바꿈은 Enter/Shift+Enter 동작 확인). 해시태그 추천 팝업이 뜨면 Esc.
   - ⚠ `ClipboardEvent('paste')`를 JS로 쏘는 방식은 화면엔 보이지만 **저장되지 않았다**(12/12~12/16 AI딱 게시물 캡션 전부 누락 확인). 쓰지 말 것.
   - [추정] 실제 키 입력은 저장될 것으로 보이나 아직 검증 전 → 첫 예약 후 6단계 검증으로 반드시 확인하고, 실패하면 즉시 중단·보고.
5. "다음"(활성화된 첫 번째) 클릭 → 4초 → 첫 번째 "예약" 버튼(탭) 클릭 → 2초 → find로 날짜·시간 ref 확보:
   - 날짜 textbox(placeholder yyyy-mm-dd): 트리플클릭 → ctrl+a → `2026-12-17` 입력 → Enter → Esc
   - 시 spinbutton: 클릭 → `07` 입력 / 분: 클릭 → `30` 입력
   - 오후면 오전/오후 spinbutton 클릭 → ArrowUp (현재 시각이 오전이면 기본값이 오전=0)
   - ref 번호는 페이지 상태에 따라 바뀐다(예: 푸리 date 162/ampm 168/hour 170/min 172, 청눈 172/178/180/182, AI딱 160/166/168/170; 로더 input을 붙였으면 +1). **항상 find 결과를 보고 쓴다.**
6. 검증 후 예약:
```js
const s=[...document.querySelectorAll('[role=spinbutton]')].map(e=>e.getAttribute('aria-valuenow')).join('|'); // 예: '1|7|30' = 오후 7:30
const d=document.querySelector('input[placeholder="yyyy-mm-dd"]').value;          // 예: '2026년 12월 17일'
if(s!=='1|7|30'||d!=='2026년 12월 17일')throw new Error('BAD '+s+' '+d);
const b=[...document.querySelectorAll('[role=button],button')].filter(b=>b.innerText.trim()==='예약');b[b.length-1].click();
await new Promise(r=>setTimeout(r,9000));
(document.body.innerText.match(/릴스가[^\n]*예약되었습니다/)||['NONE'])[0]
```
   "릴스가 처리 완료 후 2026. 12. 17.에 게시되도록 예약되었습니다"가 나와야 성공.
7. **저장 검증(필수):** 예약 목록 URL → 스크롤로 전체 로딩 → 해당 날짜·시각 행 텍스트에 캡션 첫 줄이 있는지. `이 게시물에는 텍스트가 없습니다`면 실패.
```js
for(let k=0;k<8;k++){const rs=document.querySelectorAll('[role=row]');rs[rs.length-1].scrollIntoView();await new Promise(r=>setTimeout(r,1500))}
[...document.querySelectorAll('[role=row]')].map(r=>r.innerText.replace(/\s+/g,' ')).filter(s=>s.includes('12월 17일')).join('\n')
```
8. 게시 후 팝업이 뜨면 "나중에 하기". "홍보하기" 금지.

### 예약 삭제(사용자 승인 후에만)
예약 목록 → 해당 행 `…` → 게시물 관리 → 릴스 삭제 → 확인 대화상자 "삭제" → "게시물이 삭제되었습니다" 토스트 → 목록 재확인. 같은 시각 행이 여러 개면 캡션/길이로 구분하고, 구분 안 되면 멈추고 묻는다.

## C. 댓글 키워드 → DM 자동화
1. 새 자동화 URL(`&automation_template=comment_to_inbox_v2`) → 15초 대기 → find로 이름(ref_16 근처), Messenger 체크박스(ref_20), 키워드 콤보(ref_32) 확인.
2. 이름 `"{계정명} {키워드}"` 입력 → Messenger 체크 클릭(해제) → 키워드 입력 → Enter.
3. DM 본문: 첫 번째 contenteditable에 입력(자동화 편집기에서는 paste 방식도 저장됨이 확인됨 [확인: 저장된 자동화를 다시 열어 본문 확인]. 그래도 저장 후 재확인 권장).
4. find → 공개 답글 textbox(기본값 "메시지 보내드렸습니다!") scroll_to → 트리플클릭 → ctrl+a → `DM 보냈어 안 왔으면 요청함 확인해줘` 입력.
5. 검증:
```js
const N='AI딱 특가',K='특가';
const cb=[...document.querySelectorAll('[role=checkbox],input[type=checkbox]')].map(e=>(e.getAttribute('aria-label')||'')+':'+(e.checked??e.getAttribute('aria-checked'))).join('|');
const name=document.querySelector('input[placeholder="이름을 입력하세요"]').value;
const kw=!!document.querySelector('[aria-label="'+K+' 지우기"]');
const ce=[...document.querySelectorAll('[contenteditable=true]')];
if(cb!=='설정:true|해제:false|설정:true'||name!==N||!kw||ce.length!==2||ce[1].innerText.trim()!=='DM 보냈어 안 왔으면 요청함 확인해줘')throw new Error('BAD');
```
6. "변경 사항 저장" → 8초 → 자동화 목록 재로딩 → 이름 존재 확인.
7. 기존 자동화 DM 수정: 목록 행 오른쪽 "수정" → DM 편집기 클릭 → ctrl+a → Delete → 비었는지 확인 → 새 본문 → "변경 사항 저장". (예약 작성 화면에서는 execCommand('selectAll')로 지우지 말 것 — 편집기 DOM이 깨졌던 적 있음.)

## D. 게시 후 캡션 확인 방법
- 게시됨 목록에서 제목 칸이 `이 게시물에는 텍스트가 없습니다`인지 확인.
- 또는 instagram.com/{핸들}/reels/ → 릴스 열어 캡션 영역 확인.
- 누락 시 수정: 인스타 게시물 `…` → 수정 → 캡션 실제 입력 → 완료 (사용자 승인 후, 개수 많으면 범위 확인).
