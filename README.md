# Customers are not coming, and you do not know which part of your marketing to fix first

That is the problem this repository solves.

## What this is

AID-Marketer is the front door for people who have something to sell or to make known and were never trained in marketing: a maker selling online, someone who offers a service, a company that sells to other companies, someone who built an app, a shop, someone about to start, a small nonprofit, or an employee suddenly put in charge of marketing. Its job, in one line: it looks at what you already have, finds the marketing step you are missing, runs the matching chain, and explains the answer in plain words you can act on.

AID-Marketer does not start with jargon, a template, or a lecture. It starts with whatever you already have: a name, a website, a photo, a flyer or one sentence. Your product doesn't have to be online.

People with marketing experience can start with the decision they face or a framework they want to use. The explanation follows the work and the audience, whatever the size or type of organisation.

## How to use it

Copy this into the AI you already use, add your product or business on the last line, and send it.

```
Follow this page and help me with my marketing.
https://raw.githubusercontent.com/aid-prj/marketer/main/SKILL.en.md
If you can't open the page, just say "I can't open it."

Count the heading as a question if it asks for the problem. An explicit problem in the opening request counts as answered. A medium or product name alone leaves it open. Offer the stated goal as a declarative choice without asking for confirmation again. Skip the question if answered, continuing or urgent.
For any brand build, reuse approved work and label estimates with their basis. Follow this order, purpose → reinterpretation in customer behaviour or willingness to pay → resources → resource advantage → one-sentence strategy → deployment with roles and measures → market → target → benefit → Brand Holotype Model → Perception Flow Model.
Open the links below for the steps you use. After I answer the problem question, run the code at each step and show every filled worksheet as an inline picture with the draft in this chat. Keep product features out of copy until verified.
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/docs/Marketer_Problem_Spectrum_Chain_Router_v6.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/docs/run-evidence.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/strategic-syntax-model/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/ficc-strategy-quadrant/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/brand-holotype-model/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/perception-flow-model/SKILL.md

If the runtime cannot reach GitHub, start the answer turn by running the Offline PNG renderer from the opened run-evidence.md in Python. Fill all fields using a local font, display and check each chat PNG, and embed the pictures before presenting the copy. Check the dedicated A4 separately.

From the first output, use the Python tool whose results are visible to the user. With IPython.display.Image and display, show each filled PNG directly in the chat. Embed each picture in the reply as well. Repeat this on recovery. An internal preview cannot confirm delivery.

Save the requested output when asking the problem question. The answer itself means continue drafting now. Run the renderer and return the actual draft in this response. Never end with a plan or status alone, even if pictures fail. Claim display only when the image is confirmed visible in the reply. For copy, check the claims and include --draft draft.md with the images. This grants no permission to act externally.

Before giving the draft, run display_sheet(path) for each PNG in a user-visible Python notebook. A filename alone leaves delivery open. If the helper is unavailable, import Path from pathlib and Image and display from IPython.display. Run display(Image(data=Path(path).read_bytes(), format="png", embed=True)) in that notebook.

Give each picture its own paragraph with blank lines around it. If only a label appears, follow “Recover a missing picture” in run-evidence.md. Add space outside the affected sheet, preserve every original pixel and save under a fresh name. Reattach it and check initial display and recovery separately.

My product or business (a name, a website, a photo or one sentence, any one of these):
```

日本語ではこちらです。

```
このページのとおりに、私のマーケティングを手伝ってください。
https://raw.githubusercontent.com/aid-prj/marketer/main/SKILL.md
ページを開けないときは、「開けません」とだけ答えてください。

初回の問いは見出しも含めて一つにします。最初の依頼に解決したい問題が明記されていれば回答済みです。媒体や商品名だけでは回答になりません。依頼文の目的は選択肢として言い切り、念押しの質問を続けません。回答済み、続き、緊急時はその問いも省きます。
ブランド定義を作るときは、承認済みの部分を引き継ぎ、不足は根拠つきで推定と明記します。目的 → 顧客の行動や支払意思に読み替え → 資源 → 資源の優位性 → 戦略を一文で → 役割と指標への展開 → 市場 → 対象 → ベネフィット → ブランド定義 → 認識の流れの順です。
使う手順は下のリンクから直接開いてください。困りごとに答えた後は、各段でコードを実行し、使った型を記入済みの画像にして、下書きと一緒にこの会話に貼ってください。確認できるまでは商品の機能を文案に入れないでください。
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/docs/Marketer_Problem_Spectrum_Chain_Router_v6.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/docs/run-evidence.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/strategic-syntax-model/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/ficc-strategy-quadrant/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/brand-holotype-model/SKILL.md
https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills/perception-flow-model/SKILL.md

実行先からGitHubにつながらない場合は、回答後の最初の作業として、読み込んだ run-evidence.md の「Offline PNG renderer」をPythonで実行してください。日本語フォントで型ごとに全欄を埋めた会話用PNGを作り、表示して確認し、各画像を返答に埋め込んでから文案を示してください。専用A4の検証は別に扱います。

最初の出力から、利用者に結果が見えるPythonの実行機能で、IPython.display.Image と display を使って記入済みのPNGをこの会話に直接表示してください。返信にも各画像を埋め込みます。再表示でも同じ手順を使い、内部での確認だけで表示済みとしません。

困りごとを聞く時点で、頼まれた成果物を控えます。回答を受け取ったら「先へ進んで」も同時に頼まれたものとして、すぐに描画を実行し、同じ返答に依頼の下書きそのものを入れます。画像が未完でも方針や進捗だけで終えません。回答本文で画像が見えることを確認できるまでは「表示済み」と言いません。文案は根拠を照合してから --draft draft.md で画像と一緒に出力します。外部への実行は許可されません。

下書きを出す前に、今回のPNGを利用者に見えるPythonで一枚ずつ display_sheet(path) に渡します。画像名の表示だけでは未完了です。関数が読めない場合は、pathlib の Path と IPython.display の Image、display を読み込み、同じ場所で display(Image(data=Path(path).read_bytes(), format="png", embed=True)) を使います。

画像は前後に空行を入れ、一枚ずつ独立した段落にします。名前しか出ないときは run-evidence.md の「Recover a missing picture」に沿って、該当する画像だけ外側に余白を足し、元の内容を保って別名で保存し直します。会話に貼り直し、初回の表示と再表示を分けて確かめます。

私の商品か会社（名前、ホームページ、写真、ひとこと。どれか1つ）：
```

Your AI checks the material before suggesting anything. On a new consultation it gives useful help and asks which problem to solve only if you have left it open. You can reply in your own words or let it choose. No business name or location is required. If you already answered, are continuing a project or need urgent help, the work proceeds directly.

If the instructions cannot be opened, paste [the English edition](./SKILL.en.md) or [the Japanese edition](./SKILL.md) into chat. The [procedure list](./SKILL_LINKS.md) helps find individual stages. For a review, provide the links to both revisions and use those versions throughout.

### Finding a renamed skill

The entry points remain [aid-marketer](./SKILL.md) and [aid-marketer-en](./SKILL.en.md). Search the library's [index](https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills-index.json) by current name, previous name or full legacy code. Open the listed path, following `redirect_to` where present. The [code map](https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/LEGACY_ID_MAP.csv) also lists destinations. FW-JO-027 remains searchable in both entry documents and resolves to `marketing-problem-triage` in the library.

旧コードや旧名は[スキル集の索引](https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main/skills-index.json)で検索できます。たとえば FW-JO-001 の現在の名前は `perception-flow-model` です。旧コードをURLに入れず、対応する行の `path` を開いてください。

## What you get back

Your AI researches missing information, builds any missing earlier drafts and continues through the requested result. It explains the decision, evidence, alternatives, next steps and how to tell the people involved. It keeps assumptions separate from verified features and approvals. Publishing, sending, spending and irreversible actions need explicit authority and applicable consent.

Every framework used should appear as a filled, readable image in the chat. A file or link alone leaves image delivery incomplete. If a picture cannot be displayed, the reply should name it and give its fields and reasons. Once the work is delivered, choose a recommended output or ask for another in your own words.

## Version and updates

Check the heading in the linked instructions for the current edition. The dated entries below describe earlier releases. Reload updated instructions in an ongoing chat and keep approved work. A version entry alone does not establish that a change passed a fresh chat test.

Version 0.22.4 (30 December 2026): suggests where to go next and continues into your pick.

Version 0.22.3 (30 December 2026): sample boards stay inside the decided brand direction.

Version 0.22.2 (30 December 2026): work already done in the chat is reused, not redone.

Version 0.22.1 (30 December 2026): checks on each logo and board before it is shown.

Version 0.22.0 (30 December 2026): names are shown as sixteen logos on one landscape picture.

Version 0.21.0 (30 December 2026): names need one creative jump, and may not simply restate the benefit.

Version 0.20.1 (30 December 2026): no fixed colours or looks in the slides.

Version 0.20.0 (30 December 2026): extra name checks when the buyers are Japanese.

Version 0.19.0 (30 December 2026): naming starts with a brief and ends with what is still to check.

Version 0.18.0 (30 December 2026): names start from a picture of what else does the same job, and are chosen beside their neighbours.

Version 0.17.0 (30 December 2026): a name must make sense to a stranger in one step, without its story.

Version 0.16.0 (30 December 2026): before naming, you see real names to pick from; after it, the near misses too.

Version 0.15.0 (30 December 2026): when there is a goal, strategy is worked out before the brand is defined.

Version 0.14.0 (30 December 2026): naming adds hear-and-write and association checks, gates outside the loop, and a verdict for each name.

Version 0.13.0 (30 December 2026): passing names go straight on to full brand boards, shown as images.

Version 0.12.0 (30 December 2026): names never take their words from the language of the chat unless the product belongs to that culture, and there is no preset number of names.

Version 0.11.0 (30 December 2026): content plans start from a bank of real, sourced finds; titles come from the bank, ranked, with no set number of posts.

Version 0.10.0 (30 December 2026): names are made and checked in the Brand Naming Quadrant, a closed loop of category code, sound, visual form and meaning with four gates.

Version 0.9.1 (30 December 2026): each part of the reader's job is checked for what the product changes there.

Version 0.9.0 (30 December 2026): plans no longer narrow to one theme; titles need a real finding and a reread by a fresh reader; limits only when you state them.

Version 0.8.0 (30 December 2026): topics come from the reader rather than from the words of your request, and the run uses what your business already has and free routes when a tool is not connected. Every framework sheet comes as a slide picture.

Version 0.7.0 (29 December 2026): skills hold method only. Each framework raises its own questions, the run researches them, and the reasons for each decision come from what it found.

Version 0.6.0 (29 December 2026): when a chain runs, you see each framework's sheet as it is filled, with what was decided, why, and what was not chosen.

Version 0.5.0 (29 December 2026): it asks what problem you want to solve, chooses the matching chain of skills and runs it to the end without further stops. Skill addresses now point to the current names in the library.

This is AID-Marketer front door version 0.4.0 (25 December 2026), published by AID, in [Japanese](./SKILL.md) and [English](./SKILL.en.md). What changed: it looks you up before it asks anything, it works for things that are not online, the first reply already holds something you can use, and there is an English edition. Version 0.3.0 changed the name (it was MRKTR before, and the address stays the same). If you use the message above, you always get the current version. If you pasted the text, replace it with the current one from this repository. The catalogue of proven skills it routes to lives at https://github.com/aid-prj/aid-marketing-skills

## Something wrong?

[Report it here](https://github.com/aid-prj/aid-marketing-skills/issues/new?template=report-a-fault.yml). The form belongs to the skills library and is used for AID-Marketer too. You need a free GitHub account. Everything you write there is public, so leave out names, customer details and passwords.

## Credit

Built and published by AID. The frameworks AID-Marketer routes to keep their own names and authors; AID-Marketer itself is the door that finds the right one for your problem and explains its answer plainly.
