# Frozen presentation sources and acceptance

The three scenarios are synthetic. There are four authored briefs, with two editions of the exhibition. Each edition preserves its source labels, wording, order and approved raster bytes. Evaluate slides with notes closed. The technical deck has optional delivery cues in its notes.

## Как браузер запрашивает страницу

Live lesson in Russian for first-time web students. The class should be able to explain what DNS provides, distinguish the address from the requested path, and identify the response status and body. The exchange is an illustrative HTTP/1.1 message pair after an HTTPS connection. It omits protocol negotiation and cache behavior apart from the final exercise. `field-guide.test` is fictional and `192.0.2.20` is an example address. Preserve the original address, path, headers, blank lines, case, and Cyrillic glyphs.

| Slide ID | Title | Visible source copy in order |
| --- | --- | --- |
| `web-opening` | Как браузер запрашивает страницу | `https://field-guide.test/map` · Проследим путь от адреса до ответа сервера. |
| `web-url` | Имя сайта и путь к странице | Схема · `https` · Имя сайта · `field-guide.test` · Путь · `/map` · Браузер использует имя для поиска адреса, а путь указывает, что запросить. |
| `web-dns` | DNS возвращает IP-адрес | Браузер · DNS-резолвер · `field-guide.test` · `192.0.2.20` · Ответ DNS даёт адрес для подключения. |
| `web-connect` | Соединение предшествует запросу | Браузер · Сервер · Защищённое соединение · Пример использует HTTPS и показывает сообщения HTTP/1.1 после установления соединения. |
| `web-request` | Браузер запрашивает `/map` | Браузер → сервер · Запрос A ниже · Метод GET запрашивает ресурс. Заголовок Host указывает имя сайта. |
| `web-response` | Сервер возвращает статус и тело | Сервер → браузер · Ответ B ниже · `200 OK` — ресурс получен. `Map` — тело ответа в этом примере. |
| `web-practice` | Что меняется при переходе на `/about`? | Имя сайта и схема прежние. · Запишите первую строку нового запроса. · Какой адрес может использовать браузер, если запись DNS ещё действительна? |
| `web-check` | Путь меняется, адрес может остаться | Строка запроса · `GET /about HTTP/1.1` · Действующая запись DNS · `192.0.2.20` · Имя сайта осталось прежним, поэтому браузер может использовать сохранённый IP-адрес. |

Запрос A. The line after `Host` is an empty line marking the end of the header section. It is represented as a final empty native paragraph.

```text
GET /map HTTP/1.1
Host: field-guide.test

```

Ответ B. Preserve the empty line before the body and its three ASCII characters.

```text
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 3

Map
```

The technical notes are frozen on `web-opening` as `Дайте аудитории время прочитать адрес. Затем спросите, что нужно узнать перед подключением.` and on `web-practice` as `Выдержите паузу перед показом ответа. Предложите сначала прочитать только первую строку.` A reader should be able to distinguish a DNS result from the response body and give the `/about` request line exactly. Verify the shorter request example and its answer both remain editable. Inspect `ё` in `ещё`, `й` in `Какой`, arrows, slashes, numerals and Latin text.

## The edge of the water

Self-guided introduction to three prints from the fictional tidal observatory in [the design knowledge source](../design-knowledge/source.md#the-edge-of-the-water). The following is the fixed edited slide copy. Both editions use the same semantic IDs, exact sequence and original image hashes. The gallery edition leads with the size and placement of the print. The study edition leads with type and uses a consistent left rail during the visual studies. Compare the two from anonymous sheets in color and grayscale. A reader should identify where the opening in *Slack Water* widens and what turns back in *Return Mark*.

| Slide ID | Title | Visible source copy in order |
| --- | --- | --- |
| `edge-opening` | The edge of the water | Three studies from a fictional tidal observatory · Low Bank image · Low Bank. A continuous upper band breaks into steps. |
| `edge-route` | Begin with the edge | Stand back, then move close enough to see where a contour loses its sharpness. · The prints follow an imagined low bank. They record no actual tide or location. |
| `edge-bank` | A line breaks into steps | Low Bank image · A pale band has a clean edge at left and breaks into small steps at right. · Follow the band to its end. The next mark turns downward. |
| `edge-opening-gap` | A gap opens to the right | Slack Water image · Two edges come close without joining. A central gap widens to the right. |
| `edge-return` | The pale strip turns back | Return Mark image · The opening moves to the lower edge. The pale strip turns back below it. |
| `edge-compare` | Compare where the pale strip ends | Slack Water image · Slack Water · Return Mark image · Return Mark · Find where the opening widens and where it turns back. |
| `edge-index` | Index of the studies | Native table below · Dimensions describe the fictional studies. |
| `edge-close` | Take the question outside | Choose one edge and follow it until it disappears. Notice whether its return changes the direction of your gaze. |

| Print | Room position | Year | Study size (cm) |
| --- | --- | --- | --- |
| Low Bank | Entrance | 2024 | 60 × 36 |
| Slack Water | Long wall | 2025 | 42 × 42 |
| Return Mark | Exit wall | 2026 | 60 × 36 |

| Asset ID in the existing approved manifest | Exact alternative text |
| --- | --- |
| `local-low-bank` | A pale horizontal band above dark teal water ends in three descending steps. |
| `local-slack-water` | Two offset bands face each other across an opening that widens to the right. |
| `local-return-mark` | A pale strip doubles back along the lower edge of a dark opening. |

## Refill at the counter

Self-guided decision brief for the fictional Fieldwell shop. Evaluate a bounded pilot at one counter. The model compares **4.0 kg** and **1.6 kg** of single-use packaging per **100 completed uses** and records a **42 s** median against a **45 s** ceiling. Protect the system boundary, units, denominators and editable values. The 2.4 kg absolute difference in the modeled scenarios is a packaging comparison. The model excludes production of the reusable container, transport and washing. Keep bars proportional from a shared visible zero line. There is no product image in the source. The editable refill sequence shows what the reader needs to understand.

| Slide ID | Title | Visible source copy in order |
| --- | --- | --- |
| `refill-opening` | Refill at the counter | Fieldwell shop · Fictional pilot · Can one refill station reduce single-use packaging and fit the service window? |
| `refill-loop` | One customer, three counter steps | 1. Bring the container · 2. Refill at the counter · 3. Close and check · The same container returns for the next completed use. |
| `refill-scope` | What the pilot counts | Measured in this model · Single-use packaging per 100 completed uses · Outside the model · Reusable container production, transport and washing |
| `refill-evidence` | Refill uses 2.4 kg less packaging | kg of single-use packaging per 100 completed uses · 0 · Single-use baseline · 4.0 kg · Refill pilot · 1.6 kg · Simulated comparison. Scope is limited to single-use packaging. |
| `refill-time` | A refill takes 42 seconds at the median | 42 s · Simulated median · 45 s · Service ceiling · The median is 3 s below the ceiling. Keep timing the next 100 refills. |
| `refill-review` | Check both criteria after 100 refills | Native table below |
| `refill-limit` | The model covers packaging at the counter | Reusable container production · Transport · Washing · These three effects are outside the modeled comparison. |
| `refill-decision` | Run a second 100-refill pilot | Fieldwell counter lead · Record packaging mass and service time for the next 100 completed refills. · Review against both criteria before extending to a second counter. |

| Check | Simulated result | Continue if |
| --- | --- | --- |
| Packaging / 100 uses | 1.6 kg | Below 4.0 kg |
| Median refill time | 42 s | At most 45 s |

## Shared acceptance

- All slides and semantic objects have stable IDs. Each title, label, transcript, table entry and alt description matches the source. Both exhibition editions use identical ordered semantics and contain the same approved PNGs. Decorative shapes may differ.
- The result preserves native editable text, tables, bars and diagrams. Confirm visible zero, proportional bar lengths and exact editable labels. The educational answer stays on the slide rather than exclusively in the notes.
- Compare anonymous slides as a thumbnail sheet and inspect every slide at presentation size. Record the intended focal point, level of legibility, awkward wrapping or clipping, image crop, graphical relationship and notes correspondence. Inspect the package and representative editing in PowerPoint where available. Record substitute renderer observations and independent owner review separately.
