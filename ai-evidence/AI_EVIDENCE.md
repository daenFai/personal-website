# AI Evidence — TSIS #01 Trilingual Personal Website

**Student:** Aibyn Kabdygali · **Repository:** https://github.com/daenFai/personal-website · **Site:** https://aibyn.infinityfree.io/

**AI tools used**

| Tool | Model | Used for |
|---|---|---|
| Claude (claude.ai web app, agent mode with a cloud workspace) | Claude Opus 5.5 | planning, requirements and design drafts, review of generated code, refactoring, backend, tests, debugging, report drafts |
| Bolt.new (free tokens, "Standard" mode) | not shown in the Bolt UI | first version of the website (implementation), independent agentic code review |

**How to read this document.** Each exchange gives the exact prompt and the complete response. Bolt.new responses are the original screenshots. Claude responses are copied word for word from the chat transcript (final message of the turn); files Claude created in that turn are listed and are in the repository. Prompts written in Russian are given in the original with an English summary.

**Coverage:** planning (E-01, E-02) · implementation (E-03) · review, refactoring and testing (E-04) · agentic review (E-05) · debugging (E-06, E-07, E-08).

---

## E-01 · Planning · Claude (Claude Opus 5.5) · 2026-12-03

**Exact prompt** (with the assignment PDF attached):
> У нас есть задача которую нужно выполнить на отлично. В файле написаны все требования и описание того, что нужно сделать. Давай вместе сделаем этот проект. Это действительно важно для меня. От этого проекта зависит моя оценка

*(EN: "We have a task to complete excellently. The file contains all requirements. Let's do this project together; my grade depends on it.")*

**Complete response:**

```text
Задание прочитал целиком, включая скриншоты InfinityFree. Срок сдачи — **6 декабря, 23:59**, осталось 3,5 дня. Успеть можно, если начать сегодня.

## Что нужно сдать (5 файлов, формат строгий)

| Файл | Что внутри |
|---|---|
| `01_Report.pdf` | Требования, бэклог, этика и приватность, дизайн, UML, таблица трассируемости, тесты, деплой, рефлексия на 400–600 слов |
| `02_Source` | Ссылка на GitHub, где лежат код, README.md, AGENTS.md, исходники диаграмм и лицензии |
| `03_AI_Evidence.pdf` | Минимум 6 диалогов с ИИ: точный промпт, полный ответ и ваша оценка |
| `04_Demo.txt` | HTTPS-адрес сайта, ID последнего коммита, известные ограничения |
| `05_presentation.pptx` | История разработки, ключевые функции, трудности, краткое изложение отчёта |

Сам сайт должен быть на казахском, русском и английском, работать на телефоне и компьютере и висеть на InfinityFree по HTTPS.

## План

1. **Сегодня:** требования (8+ FR, 6+ NFR, 6+ user stories), контент, карта сайта, вайрфреймы, UML-диаграммы, первая версия сайта.
2. **4 декабря:** переводы на три языка, доступность, код-ревью от ИИ-агента, Git-репозиторий.
3. **5 декабря:** деплой на InfinityFree, 12+ тестов, тест с живым человеком.
4. **6 декабря:** отчёт, AI Evidence, презентация, запас времени, сдача.

Предлагаю такой стек: чистый HTML, CSS и JavaScript, по отдельной папке на каждый язык (`/kk/`, `/ru/`, `/en/`). Так у каждой страницы будет правильный `lang` и свои метаданные, а сайт будет работать даже без JS. Авторизацию лучше не делать: она необязательна, а за слабую реализацию снимают баллы.

## Что можете сделать только вы

Здесь я ничего выдумывать не буду, потому что преподаватель может это проверить, а придуманные данные завалят работу:
- аккаунты на InfinityFree и GitHub, загрузка файлов, скриншоты;
- тестирование с другим человеком (друг или одногруппник, 10 минут);
- реальные записи о чекпоинтах с преподавателем;
- на защите вы должны уметь объяснить код. Буду объяснять всё по ходу работы.

## Что мне нужно от вас сейчас

Пишите как удобно, можно на русском и списком:

1. **Имя**, как оно будет на сайте (можно только имя или псевдоним)
2. **KBTU:** факультет, специальность, курс
3. **Школа**, которую закончили (название и город, если готовы это публиковать)
4. **Пройденные предметы**, 4–8 штук, по 1 строке о каждом: что изучали
5. **Проекты:** что делали, есть ли ссылки на GitHub
6. **Хобби и интересы**
7. **Достижения:** олимпиады, сертификаты, конкурсы (только реальные)
8. **Внеучебное:** клубы, волонтёрство, спорт
9. **Планы** на учёбу и карьеру
10. **Контакты** для сайта: например, учебная почта, LinkedIn, GitHub. Без телефона и адреса.
11. **Родной язык:** казахский, русский или другой
12. **Стиль сайта:** минималистичный, как karpathy.ai, или поярче, с анимациями? Есть любимые цвета?
13. **Платформа для вайб-кодинга:** в задании нужно указать её название. Можно сгенерировать первую версию в Bolt.new по промпту, который я напишу, а дальше дорабатывать вместе. Можно указать меня (Claude) как основной инструмент. Первый вариант надёжнее совпадает с формулировкой задания.

И сразу совет: сохраняйте этот чат. Наши обсуждения можно использовать как записи в `03_AI_Evidence.pdf` (инструмент: Claude, модель Claude Opus 5.5).

Как только пришлёте данные, начинаю с требований и первой версии сайта.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Deliverables checklist, 4-day plan, stack (vanilla HTML/CSS/JS, one folder per language), decision not to build login | Plan relied on facts only I could give | I supplied my real data (E-02); I chose Bolt.new as the platform | Compared the checklist with the assignment PDF (deliverables table and T1–T8) |

---

## E-02 · Planning and design · Claude (Claude Opus 5.5) · 2026-12-03

**Exact prompt:**
> 1. Aibyn 2. School of Information Technology and Engineering 3. КГУ Общеобразовательная школа села Ыбырая Алтынсарина отдела образования по Целиноградскому району управления образования Акмолинской области 4. Предметы которые я лучше всего запомнил: Computer Networks, Statistics, Blockchain technology and Applications, Databases, Calculus, Algorithms and Data Structures, Programming Principles, Web Development 5. Мой гитхаб: https://github.com/daenFai; Делал в основном учебные проекты 6. Компьютерные игры, история, стратегии, художественная литература, фехтование, музыка, языки 7. Участвовал в бизнес кейсах, хакатонах 8. Студенческое правительство своего факультета, волонтерство 9. Планирую развиваться в data, blockchain, security сферах 10. Линкедин - https://www.linkedin.com/in/aibynkabdygali, Гитхаб - https://github.com/daenFai 11. Казахский и русский 12. Поярче, с анимациями. Любимые цвета - синий, белый, серый 13. Давай в bolt new попробуем

*(EN: my personal details, subjects, interests, activities, plans, contacts, design wishes, and the choice of Bolt.new.)*

**Complete response** (final message; files created in this turn: `docs/01_requirements.md`, `docs/02_content_privacy.md`, `docs/03_design.md`, `diagrams/*.mmd`, `AGENTS.md`, `README.md`, `ai-evidence/AI_LOG.md`, `prompts/01_initial_bolt_prompt.md` — first commit of the repository):

```text
Первая итерация документации готова. Это основа для заданий T1–T3 и для будущего `01_Report.pdf`.

**Что я подготовил:**
- **`01_requirements.md` (T1):** целевая аудитория, рамки проекта, ограничения, 7 рисков, 13 функциональных (FR) и 9 нефункциональных (NFR) требований, 8 user stories с 16 критериями Given/When/Then, бэклог и две итерации.
- **`02_content_privacy.md` (T2):** перечень контента на трёх языках, классификация личных данных, оценка рисков и текст заявления о приватности.
- **`03_design.md` (T3):** карта сайта, вайрфреймы для компьютера и телефона, архитектура, механизм переключения языков, 5 дизайн-решений с плюсами и минусами.
- **Диаграммы в папке `diagrams/`:** use case, две sequence-диаграммы и component-диаграмма в формате Mermaid. GitHub показывает их как картинки.
- **`AGENTS.md`, `README.md` и журнал `AI_LOG.md`** для `03_AI_Evidence.pdf`. В журнале уже записаны два наших диалога.

**Что сделать вам сейчас:**
1. **Пришлите специальность и курс.** В промпте эти два места помечены ⚠, вставьте их перед отправкой. Например: «Information Systems, 2nd year».
2. **Проверьте раздел про предметы** в промпте. Описания я написал по типовым программам. Если в KBTU что-то изучали иначе, поправьте.
3. **Откройте bolt.new и вставьте весь промпт одним сообщением.**
4. **Сохраните доказательства:** скриншот промпта и первого ответа Bolt, название модели, если оно видно. Затем скачайте проект через Export / Download ZIP. Этого требует T4: точный первый промпт и первый результат.
5. **Пришлите мне ZIP от Bolt.** Я проверю, что получилось: качество казахского текста, выдуманные факты, лишние файлы, доступность. Наши правки потом пойдут в отчёт как итерация 2.
6. **Создайте на GitHub публичный репозиторий**, например `personal-website`. Закиньте туда файлы из архива и сделайте первый коммит: `docs: requirements, design and UML baseline`. Коммиты должны быть содержательными, поэтому делайте их после каждого шага, а не одним махом в конце.
7. **Сегодня или завтра зарегистрируйтесь на InfinityFree и создайте субдомен.** Бесплатный SSL иногда активируется не сразу, поэтому лучше начать заранее.

Если Bolt всё-таки сделает проект на React/Vite, не переживайте. Это ожидаемый риск, он записан как R-2 и тоже пойдёт в отчёт как найденная проблема с исправлением.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Requirements, privacy review, design, UML sources, Bolt prompt | Major and year unknown (marked ⚠); subject descriptions written from typical syllabi | I gave "Information Systems, 3rd year"; I checked every subject description and confirmed them | I read every requirement and claim against my real data; no invented achievements (hackathons and cases described without results) |

---

## E-03 · Implementation · Bolt.new · 2026-12-03

**Exact prompt:** the full text of `prompts/01_initial_bolt_prompt.md` (in the repository), pasted as one message. Screenshot of the prompt before sending:

![E03 prompt](screenshots/E03_1_bolt_prompt.png)

**Complete response** (Bolt chat) and first preview:

![E03 answer 1](screenshots/E03_2_bolt_answer.png)
![E03 answer 2](screenshots/E03_3_bolt_answer.png)
![E03 preview](screenshots/E03_4_bolt_preview.png)

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Whole first version: chooser, 3 language pages, 404, CSS, JS, favicon, README (committed unmodified as the 2nd commit) | 11 defects D-01…D-11: header wrapping at 768–1100 px; Kazakh errors («ҚБЖМ», «Сайыс» for fencing, «Атаңызды» = "your grandfather"); bolt.new og:image; Vite leftovers; form success without checking server JSON; ES5 style; no backend | Fixed in E-04 (separate commits per defect) | Screenshots at 375–1440 px in headless Chrome; my native-speaker review of KK/RU; Playwright tests |

---

## E-04 · Review, refactoring, testing · Claude (Claude Opus 5.5) · 2026-12-03

**Exact prompt:** «Вот необходимые результаты» *(EN: "Here are the required results")* with the Bolt project ZIP and the four screenshots from E-03 attached.

**Complete response** (final message; work done in this turn: commits "chore: remove Vite boilerplate…", "fix(i18n): correct Kazakh translation errors…", "fix(layout): keep header on one row…", "refactor(js): ES6 syntax, JSON-aware form submit…", "feat(contact): PHP form handler…", "test: Playwright end-to-end checks…", "docs: iteration 2 defect log…"):

```text
Bolt справился неплохо: правильная структура, никакого React, переключатель языков сохраняет раздел, доступность заложена. При ревью я нашёл 11 дефектов (D-01…D-11). Все они исправлены и лежат в репозитории отдельными коммитами.

**Самые важные находки** (пригодятся в отчёте и на защите):
- **D-04:** в казахском сообщении об ошибке формы стояло «Атаңызды жазыңыз», то есть «напишите вашего дедушку». Правильно: «Атыңызды жазыңыз».
- **D-03:** фехтование было переведено как «Сайыс», что значит «состязание». Исправил на «Семсерлесу».
- **D-02:** Bolt придумал аббревиатуру «ҚБЖМ». Правильно: «Қазақстан-Британ техникалық университеті (ҚБТУ)».
- **D-01:** на ширине экрана 768–1100 px меню переносилось на вторую строку и вылезало из шапки.
- **D-06, D-07:** в коде остались мета-теги с картинкой bolt.new и заготовки Vite, удалил.

**Что добавил:**
- `contact.php`: проверка данных на сервере, ловушка для ботов, лимит 3 сообщения за 10 минут, запросы к базе через PDO. Вместо IP хранится хэш с солью.
- `.htaccess`: принудительный HTTPS, своя страница 404, заголовки безопасности, закрытый доступ к `config.php`.
- `tests/e2e_test.py`: 17 автоматических тестов, привязанных к критериям AC. Локально проходят 16. Не проходит только TC-16 (страница 404): встроенный PHP-сервер не читает `.htaccess`, поэтому этот тест сработает только на Apache, то есть на InfinityFree.

**Вам сейчас:**
1. **Пройдитесь по казахскому тексту на сайте сами.** Вы носитель языка, а в отчёте должно стоять, что переводы проверял автор. Если что-то звучит неестественно, пришлите, поправлю.
2. **Залейте репозиторий на GitHub.** Создайте пустой публичный репозиторий `personal-website` без README, распакуйте архив и выполните:
   cd aibyn-portfolio
   git remote add origin https://github.com/daenFai/personal-website.git
   git push -u origin main
   Коммиты подписаны именем Aibyn, в каждом есть строка Co-Authored-By с указанием Claude. Это честно отражает работу с ИИ и подходит для T7.
3. **InfinityFree:** создайте аккаунт и субдомен, включите SSL и создайте базу MySQL. Пришлите мне адрес субдомена, и я дам пошаговую инструкцию по загрузке и проверке.

Следом пойдут код-ревью от отдельного ИИ-агента для T7 (3 принятых, 1 исправленная и 1 отклонённая рекомендация), деплой и тест с живым человеком, затем отчёт, AI Evidence и презентация.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| All fixes, `contact.php`, `.htaccess`, `schema.sql`, refactored `main.js`, test suite | TC-16 cannot pass on `php -S` (no `.htaccess`) — test environment, not a defect | Kept the test; verified it later on Apache (passes on the live site) | I re-read the Kazakh page myself and confirmed each translation fix; `curl` checks of `contact.php` (405 / 400 / 403 / 200 / 500); 16/17 locally |

---

## E-05 · Agentic code review · Bolt.new · 2026-12-03

**Exact prompt:** the full text of `prompts/02_bolt_agentic_review_prompt.md` (read-only senior-reviewer instruction with requirements, constraints, five review areas and a fixed table format), sent in a new Bolt project imported from GitHub:

![E05 import and prompt](screenshots/E05_00_bolt_import_and_prompt.png)

**Complete response** (13 screenshots, in order):

![E05 01](screenshots/E05_01_bolt_review.png)
![E05 02](screenshots/E05_02_bolt_review.png)
![E05 03](screenshots/E05_03_bolt_review.png)
![E05 04](screenshots/E05_04_bolt_review.png)
![E05 05](screenshots/E05_05_bolt_review.png)
![E05 06](screenshots/E05_06_bolt_review.png)
![E05 07](screenshots/E05_07_bolt_review.png)
![E05 08](screenshots/E05_08_bolt_review.png)
![E05 09](screenshots/E05_09_bolt_review.png)
![E05 10](screenshots/E05_10_bolt_review.png)
![E05 11](screenshots/E05_11_bolt_review.png)
![E05 12](screenshots/E05_12_bolt_review.png)
![E05 13](screenshots/E05_13_bolt_review.png)

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| 14 findings; decisions in `docs/05_agentic_review.md`: 9 accepted, 3 corrected/partly accepted, 2 rejected | #2: the agent's colour `#0284C7` gives 4.10:1 — still fails 4.5:1; #1: its fix would flash content (deferred script) and needs no inline JS under our CSP; #5: false positive — Bolt itself committed `package-lock.json` during import | Used `#0369A1` (5.93:1); `<noscript>` stylesheet; rejected #5 and #12 with reasons | Computed WCAG contrast; headless Chrome with JS disabled (opacity 0 → 1); `git ls-files`; tests re-run 16/17 |

---

## E-06 · Debugging (Git) · Claude (Claude Opus 5.5) · 2026-12-03

**Exact prompt** (terminal output pasted, complete):
```text
(base) aibynkabdygali@Blablabook aibyn-portfolio % git am /Users/aibynkabdygali/Downloads/review-fixes/*.patch
Applying: fix(a11y): apply agentic review findings #1 #2 #6 #7 #8 #10 #13 #14
Applying: docs: agentic review decisions (accepted / corrected / rejected) and Bolt evidence screenshots
(base) aibynkabdygali@Blablabook aibyn-portfolio % git push
To https://github.com/daenFai/personal-website.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/daenFai/personal-website.git'
hint: Updates were rejected because the remote contains work that you do
hint: not have locally. This is usually caused by another repository pushing
hint: to the same ref. You may want to first integrate the remote changes
hint: (e.g., 'git pull ...') before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```
Follow-up prompt with the result of the suggested inspection:
```text
(base) aibynkabdygali@Blablabook aibyn-portfolio % git fetch
git log --oneline main..origin/main
git diff --stat main...origin/main
remote: Enumerating objects: 12, done.
remote: Counting objects: 100% (12/12), done.
remote: Compressing objects: 100% (6/6), done.
remote: Total 10 (delta 4), reused 9 (delta 3), pack-reused 0 (from 0)
Unpacking objects: 100% (10/10), 2.93 KiB | 300.00 KiB/s, done.
From https://github.com/daenFai/personal-website
   13800fa..d8ee5cc  main                          -> origin/main
 * [new tag]         bolt/default-social-meta-tags -> bolt/default-social-meta-tags
d8ee5cc (tag: bolt/default-social-meta-tags, origin/main) Add default social meta tags
00495cf update from bolt agent
3eeeaf1 Add package-lock.json
 .bolt/memory.md   | 36 ++++++++++++++++++++++++++++++++++++
 index.html        |  3 +++
 package-lock.json |  6 ++++++
 3 files changed, 45 insertions(+)
```

**Complete response** (to the second prompt):
```text
Ситуация понятная и для отчёта даже полезная. При импорте Bolt сам сделал три коммита в ваш GitHub и вернул ровно то, что мы удалили как дефекты:
- `package-lock.json` и `.bolt/memory.md` — это дефект D-07, служебные файлы;
- мета-теги с картинкой bolt.new в `index.html` — это дефект D-06.

Заодно стало понятно, откуда взялось замечание №5 в ревью: Bolt нашёл `package-lock.json`, который сам же и добавил.

Bolt-коммиты не удаляем, а откатываем новым коммитом. Так история останется честной: будет видно, что агент сделал и как вы это исправили. Выполните по очереди:

git pull --no-rebase --no-edit
git rm -r -q .bolt package-lock.json
sed -i '' -E '/og:image|og:title|og:description|twitter:/d' index.html
grep -n "bolt.new\|og:\|twitter:" index.html

Последняя команда должна ничего не вывести. Это значит, что теги удалены.

Потом запретите Bolt возвращать эти файлы и закоммитьте:

printf '\n# Bolt.new environment files (auto-committed by Bolt on import)\n.bolt/\npackage-lock.json\n' >> .gitignore
git add -A
git commit -m "revert: remove files auto-committed by Bolt on import (.bolt, package-lock.json, bolt.new og meta) - reintroduced D-06/D-07"
git push

**Если после `git pull` появится `CONFLICT`** в `index.html`, пришлите вывод мне и дальше ничего не делайте.

И ещё: в этом проекте Bolt больше ничего не меняйте и не нажимайте кнопки «Fix…». Любое действие там может снова отправить коммиты в GitHub. Проект нужен только как ссылка для `02_Source`. Этот эпизод я потом добавлю в документ ревью и в рефлексию как урок про контроль над агентами.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Diagnosis (agent wrote to the repo during a "read-only" task) and merge procedure | The merge stopped with a conflict in `index.html`; Claude then gave `git checkout --ours index.html` + `git rm` | Merge commit "merge: discard files auto-committed by Bolt…"; `.bolt/` and `package-lock.json` added to `.gitignore` | `git status` clean; Claude fetched the public repo and confirmed: no Bolt files, no og tags, `?v=2` links present, 16/17 tests |

---

## E-07 · Debugging (deployed contact form) · Claude (Claude Opus 5.5) · 2026-12-05

**Exact prompt:** screenshot of the browser DevTools Network tab + «Вот. В Response ничего нет» *(EN: "Here. The Response is empty")*:

![E07 devtools](screenshots/E07_1_devtools_500_empty.png)

**Complete response** (Claude reproduced the error locally, then answered):
```text
Нашёл причину: я воспроизвёл вашу ошибку у себя один в один. Тот же статус `500`, те же заголовки JSON и пустой ответ.

**Причина почти наверняка в кавычках в `config.php`.** TextEdit на Mac автоматически заменяет прямые кавычки `'` на «умные» `‘ ’`. Для PHP это синтаксическая ошибка. Скрипт падает в момент чтения конфига, ещё до того, как успевает что-то ответить, поэтому ответ пустой. Неверный пароль от базы дал бы другую картину: в ответе был бы текст `"code":"server_error"`.

**Как исправить:** создайте `config.php` заново во встроенном редакторе InfinityFree, там умных кавычек нет.
1. Панель InfinityFree → **File Manager** → `htdocs`.
2. Удалите старый `config.php`.
3. Создайте новый файл: кнопка **New File**, имя `config.php`. Откройте его на редактирование.
4. Скопируйте блок ниже кнопкой копирования, вставьте и замените значения в кавычках. Кавычки не трогайте.
   <?php
   return [
       'db_host' => 'sqlXXX.infinityfree.com',
       'db_name' => 'if0_43606317_XXXX',
       'db_user' => 'if0_43606317',
       'db_pass' => 'PASSWORD',
       'ip_salt' => 'kz2026-random-salt-aibyn-portfolio-x7q9',
   ];
5. Сохраните и снова отправьте сообщение через форму.

Если File Manager не работает, можно и через TextEdit, но сначала: меню **Format → Make Plain Text**, затем **Edit → Substitutions → снять галочку Smart Quotes**.

**Улучшение кода:** я также поменял `contact.php`. Теперь даже если конфиг сломан, сервер отвечает понятным JSON (`server_error`), а не пустотой. Это пойдёт в отчёт как дефект, найденный при деплое.
```
Second prompt: `{"ok":false,"code":"server_error"} ошибка все равно. Сообщение не отправляется`. Claude wrote a temporary diagnostic script `tools/diag.php` (prints each step, never the password). Its output on the server:

![E07 diag](screenshots/E07_2_diag_output.png)

Claude's response to that output:
```text
Причина нашлась. В `config.php` осталась заготовка из моего шаблона: `db_name` равно `if0_43606317_XXX`. Базы с таким именем нет, поэтому MySQL отказывает в доступе (ошибка 1044). Всё остальное в порядке: хост `sql203.infinityfree.com`, пользователь и пароль принимаются, синтаксис файла правильный.

**Как исправить:**
1. В панели InfinityFree откройте **MySQL Databases** и посмотрите точное имя вашей базы в колонке **Database Name**. Оно выглядит как `if0_43606317_portfolio` или с другим окончанием, которое вы задали при создании. Если базы в списке нет, создайте её, а затем выполните в её phpMyAdmin SQL с таблицей `messages`.
2. В File Manager откройте `config.php` и замените `if0_43606317_XXX` на это имя. Кавычки не трогайте.
3. Сохраните и снова откройте `https://aibyn.infinityfree.io/diag.php`. Должны быть все `[OK]` и строка «All checks passed».
4. **Удалите `diag.php` с сервера.**
5. Отправьте сообщение через форму и проверьте, что оно появилось в phpMyAdmin в таблице `messages`.

Если на шаге 3 появится `[FAIL] table 'messages' exists`, значит таблица создана в другой базе. Тогда откройте phpMyAdmin именно этой базы и выполните там SQL из прошлого сообщения.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Root causes D-12 (smart quotes) and D-14 (placeholder DB name); hardened `contact.php` (try/catch Throwable, `is_array`); `diag.php` | The DB-name placeholder came from the config template given earlier — the template itself made the mistake easy | Recreated `config.php` as plain text; created the database and table; deleted `diag.php` from the server right after use | All diag checks OK; message row visible in phpMyAdmin; TC-10 passes on the live site |

---

## E-08 · Debugging (automated tests on the live site) · Claude (Claude Opus 5.5) · 2026-12-05

**Exact prompt:** the full terminal output of `python tests/e2e_test.py https://aibyn.infinityfree.io` (pasted as an attachment, complete): TC-01…TC-09 ran, **TC-03 FAIL** (`…/ru/` without `#education`), then a crash in TC-10 caused by our CSP:
```text
(base) aibynkabdygali@Blablabook aibyn-portfolio % pip install playwright
python -m playwright install chromium
python tests/e2e_test.py https://aibyn.infinityfree.io
Collecting playwright
  Downloading playwright-1.65.3-py3-none-macosx_11_0_arm64.whl.metadata (3.3 kB)
Requirement already satisfied: greenlet<4.0.0,>=3.1.1 in /Library/anaconda3/lib/python3.13/site-packages (from playwright) (3.1.1)
Downloading playwright-1.65.3-py3-none-macosx_11_0_arm64.whl (48.8 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 48.8/48.8 MB 19.2 MB/s eta 0:00:00
Installing collected packages: playwright
Successfully installed playwright-1.65.3
Downloading Chrome for Testing 159.0.8154.6 (playwright chromium v1255) from https://cdn.playwright.dev/builds/cft/159.0.8154.6/mac-arm64/chrome-mac-arm64.zip
191.9 MiB [====================] 100% 0.0s
Chrome for Testing 159.0.8154.6 (playwright chromium v1255) downloaded to /Users/aibynkabdygali/Library/Caches/ms-playwright/chromium-1255
Downloading FFmpeg (playwright ffmpeg v1013) from https://cdn.playwright.dev/dbazure/download/playwright/builds/ffmpeg/1013/ffmpeg-mac-arm64.zip
1.4 MiB [====================] 100% 0.0s
FFmpeg (playwright ffmpeg v1013) downloaded to /Users/aibynkabdygali/Library/Caches/ms-playwright/ffmpeg-1013
Downloading Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) from https://cdn.playwright.dev/builds/cft/159.0.8154.6/mac-arm64/chrome-headless-shell-mac-arm64.zip
100.8 MiB [====================] 100% 0.0s
Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) downloaded to /Users/aibynkabdygali/Library/Caches/ms-playwright/chromium_headless_shell-1255
PASS  TC-01 [AC-01] Chooser shows Қазақша/Русский/English - ['Қазақша', 'Русский', 'English']
PASS  TC-02 [AC-02] Saved language redirects, ?choose=1 shows chooser 
FAIL  TC-03 [AC-03] /en/#education -> RU keeps #education - https://aibyn.infinityfree.io/ru/
PASS  TC-04 [AC-04] Switcher visible, current language marked 
PASS  TC-05 [NFR-08] lang/charset/title correct; Kazakh letters render - kk:Айбын — ҚБТУ студенті, ақпараттық жүйелер; ru:Айбын — студент КБТУ, информационные системы; en:Aibyn — Information Systems student at KBTU
PASS  TC-06 [AC-05/AC-06] Education (2 items) and >=8 subjects in all languages 
PASS  TC-07 [AC-07] All target=_blank links have rel=noopener - 3 links
PASS  TC-08 [AC-09] Empty submit shows Kazakh error, no request - Атыңызды жазыңыз.
PASS  TC-09 [AC-09] Invalid e-mail shows Russian error 
Traceback (most recent call last):
  File "/Users/aibynkabdygali/Desktop/SWE_project/aibyn-portfolio/tests/e2e_test.py", line 113, in <module>
    pg.wait_for_function("document.querySelector('.form__status').classList.contains('is-success') || document.querySelector('.form__status').classList.contains('is-error')")
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/sync_api/_generated.py", line 21268, in wait_for_function
    self._sync(
    ~~~~~~~~~~^
        self._impl_obj.wait_for_function(
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<4 lines>...
        )
        ^
    )
    ^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/_sync_base.py", line 124, in _sync
    return task.result()
           ~~~~~~~~~~~^^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/page.py", line 1609, in wait_for_function
    return await self._main_frame.wait_for_function(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        expression=expression, arg=arg, timeout=timeout, polling=polling
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/frame.py", line 1209, in wait_for_function
    result = await self._channel.waitForFunction(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<8 lines>...
    )
    ^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/channel_owner.py", line 398, in _mapped
    return mapper(await awaitable)
                  ^^^^^^^^^^^^^^^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/channel_owner.py", line 387, in finish
    raise e from None
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/channel_owner.py", line 352, in finish
    result = await zone.run_async(lambda: awaitable)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/anaconda3/lib/python3.13/site-packages/playwright/_impl/utils/zones.py", line 58, in run_async
    return await func()
           ^^^^^^^^^^^^
playwright._impl._errors.Error: Page.wait_for_function: EvalError: Evaluating a string as JavaScript violates the following Content Security Policy directive because 'unsafe-eval' is not an allowed source of script: script-src 'self'".                                                                                                                               
                                                                                                                                                                                     
    at eval (<anonymous>)                                                                                                                                                            
    at predicate (eval at evaluate (:370:30), <anonymous>:4:60)                                                                                                                      
    at next (eval at evaluate (:370:30), <anonymous>:29:33)                                                                                                                          
(base) aibynkabdygali@Blablabook aibyn-portfolio % в
```

**Complete response:**
```text
Я исправил тестовый скрипт. Обе проблемы были в нём, а не в сайте.

- **Обрыв на TC-10.** Скрипт ждал ответа формы через выполнение JavaScript из строки, а CSP сайта такое запрещает. Это подтверждение, что защита работает. Теперь скрипт ждёт появления сообщения о статусе по CSS-селектору.
- **TC-03 FAIL.** Каждая новая вкладка в тесте была как новый посетитель. InfinityFree при первом визите показывает проверку от ботов с редиректом, и `#education` терялся. Теперь все проверки идут в одном браузерном профиле, как у живого человека, а к разделу тест переходит кликом по меню.

Локально 16 из 17. TC-16, страница 404, по-прежнему проверяется только на Apache.

**Примените патч и запустите заново:**
git am ~/Downloads/0001-test-shared-browser-context-*.patch
git push
python tests/e2e_test.py https://aibyn.infinityfree.io

Ожидаю 17 из 17. Если что-то снова FAIL, пришлите вывод, разберёмся.

**Учтите:** TC-10 на живом сайте отправляет одно настоящее тестовое сообщение. Если сразу после этого проверять вручную «4 сообщения подряд», лимит 3 сообщения за 10 минут сработает раньше. Поэтому ручную проверку лимита делайте минут через 10 после тестов.

Оба случая с тестами я тоже запишу в отчёт. Тест, который упал из-за CSP, хорошо показывает, что защита реально работает.
```

| Output used | Problems found | Changes made | Verification |
|---|---|---|---|
| Fixed test script (shared context, selector wait, TC-03 via nav click) | The first test design did not model a real visitor on a host with a bot check | Commit "test: shared browser context (host bot check), selector wait instead of eval…" | Re-run on the live site: **17/17 checks passed** |

---

## Summary of verification

Every AI output in this project was checked before use: generated code by line-by-line review and screenshots at six widths; translations by my own native-speaker reading; agent review findings by measurement (contrast), headless browser tests and Git inspection; debugging hypotheses by local reproduction and a diagnostic script. Two AI suggestions were wrong (E-05 #2 colour, E-05 #5 false positive) and one AI action was harmful (E-06, Bolt's auto-commits) — all three were caught by verification, not by trusting the tool.
