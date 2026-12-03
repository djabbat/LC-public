# ARGUS — Чек-лист «Закрыть возражения» (по ограничениям Yao 2026 §8 + failure modes §7.2)

**Дата:** 2026-11-11
**Источник:** Yao M. (2026). «The centriole as a fourth counter of replicative aging: A systems analysis of ARGUS…» *Longevity Horizon* 2(6), Art. 23. DOI 10.65649/bdm4f1i2
**Мастер-анализ:** `~/Desktop/Services/docs/ANALYSIS_2026-11-11_ARGUS_Systems_Analysis_Yao_Ming.md`
**Назначение:** превратить готовый критический разбор внешнего автора (CAS) в **план закрытия возражений** для ARGUS-OS1/OS3 и грантовых заявок (CIRCBIO-07, EIC Pathfinder, StemEntropy). Это те возражения, которые выдвинет рецензент; закрываем заранее.

**🆕 2026-11-26 — готовые грантовые текстовые блоки:** для cover letters CIRCBIO-07/EIC подготовлен файл `LC/MCARA/ARGUS_grant_paragraph_centrosome_amplification_2026-11-26.md` (Block A = rationale по амплификации центросом; Block B = safety для лиминации CEDAR; Block C = таблица readout'ов; верифицированные PMID). Источник — `docs/ANALYSIS_2026-11-26_CentrioleDuplication_Controls_Sluder_Song.md` + `EVIDENCE.md` (блок NEW 2026-11-26).

**Легенда статуса:** ⬜ не начато · 🟡 частично · ✅ закрыто в дизайне/тексте · 📌 требует решения Джабы

---

## 5 ограничений из §8 статьи Yao (главные)

### Л1. «Возраст центриоли C. elegans ≠ возраст млекопитающего»
> Центриоли червя лишены ацетилирования/глутамилирования, накапливающихся у млекопитающих (Woglar 2022). «Возраст» в OS1 отражает assembly state и перицентриолярный набор, а не кумулятивную модификацию.

| Действие | Где | Статус |
|---|---|---|
| В OS1-дизайне/протоколе зафиксировать явное определение «возраста» (= assembly state + PCM-набор, НЕ PTM-нагрузка) и его границу применимости | `LC/MCARA/ARGUS_TRD_v0.9b.md`, ARGUS-OS1 протокол | ⬜ |
| В OS2 (RPE1, mammalian) включить **PTM-маркеры возраста**: тубулин-PTM, Odf2, Cep164 — как независимые age/state-ридауты (это уже предложено Yao §7.2) | ARGUS-OS2 дизайн | ✅ **ДИЗАЙН-ДОК СОЗДАН 2026-11-11**: `LC/MCARA/ARGUS_OS2_PTM_readouts.md` (панель Cep164+Odf2+полиглутамилирование, H1–H3, scale-дискриминатор) |
| В грантовой заявке — явная секция «обобщение OS1→mammal — это инференция, а не находка» (де-риск) | CIRCBIO-07 / EIC cover letters | 📌 готовые блоки: `ARGUS_grant_paragraph_centrosome_amplification_2026-11-26.md` (Block A/B/C + PMID); вставить при сборке cover letter |
| EM на эндпоинтах (структурная верификация) | ARGUS-OS1 пилот | 🟡 (частично в дизайне) |

**Ссылка:** Woglar et al. 2022, *PLoS Biol* 20(9):e3001784. DOI 10.1371/journal.pbio.3001784

### Л2. «Иммортальность hTERT-линий не установлена»
> Нет единого принятого стандарта оценки «бесконечности» hTERT-иммортализованной линии (Shitova 2024). Четвёртый счётчик должен тестироваться клонально, line-by-line, а не предполагаться из теломеразного фона.

| Действие | Где | Статус |
|---|---|---|
| В ARGUS-OS2/OS3 дизайн: **клональные линии** + явный протокол оценки иммортальности (контроль кризиса/сененсценс-маркеры, кариотип, клональность) | ARGUS-OS2/OS3 | ✅ зафиксировано: OS2 — клональная стратегия и hTERT-дисклеймер в `ARGUS_OS2_PTM_readouts.md` (H1–H3); OS3 — см. `ARGUS_OS3_decision_tree.md` |
| Связать с уже готовой статьёй «The Immortalization Phenomenon» (LH 2(6) `10.65649/0vx5zphn`) — трёхрукавный пререгистрированный эксперимент | `Services/publications/` Immortalization | ✅ (статья есть) |
| В гранте: заявить «иммортальность тестируется клонально» как явный план | CIRCBIO-07 / EIC | 📌 вставить в cover letters; Block B (`ARGUS_grant_paragraph_centrosome_amplification_2026-11-26.md`) уже даёт safety-рамку (мониторинг de novo ре-сборки после Eliminate) |

**Ссылка:** Shitova, Alpeeva & Vorotelyak 2024, *IJMS* 25(23):13054. DOI 10.3390/ijms252313054

### Л3. «Трансплантация одиночной центриоли технически экстремальна»
> Исторический успех — трансплантация целой центросомы в ооциты морской звезды. Программа секвенирует whole-centrosome proof-of-concept до single-centriole работы; риск заложен как staged fallback.

| Действие | Где | Статус |
|---|---|---|
| Зафиксировать **последовательность: целая центросома (POC) → одиночная центриоль** в OS3-роадмапе | ARGUS-OS3 | ✅ `ARGUS_OS3_decision_tree.md` §4 (обязательная секвенция POC → single) |
| OET-манипуляция (OS4) — enabling tech для трансплантации; включить в OS3-зависимость | ARGUS-OS4 → OS3 | ✅ `ARGUS_OS3_decision_tree.md` §4 (OET/микророботы Zhang 2019; грипперы Iványi & Kelemen 2024) |
| В гранте: явная фаза POC-целая-центросома с фолбэком (де-риск «technical failure risk is real») | CIRCBIO-07 / EIC | 📌 вставить в cover letters |

**Ссылки:** Khodjakov et al. 2002 *JCB* 158(7):1171–1181 (PMID 12356862, de novo); Zhang et al. 2019 *PNAS* 116(30):14823–14828. DOI 10.1073/pnas.1903406116 (OET-микророботы)

### Л4. «Окна наблюдения конечны; не-детект ≠ отсутствие предела»
> Скрытый репликативный предел иммортализованных линий ~1000 делений × ~1 деление/день = годы прямого наблюдения. Не-детекция в окне ≠ отсутствие предела.

| Действие | Где | Статус |
|---|---|---|
| В каждом отчёте OS1/OS2 явно фиксировать **границы окна** и формулировку «claim о окне, не о конечной судьбе» | ARGUS-OS1/OS2 отчёты | ✅ **ДИЗАЙН-ДОК СОЗДАН 2026-11-11**: `LC/MCARA/ARGUS_OS1_observation_windows.md` (M1 snapshot-report, M6 non-detection-дисклеймер); для immortalized — уже в `ARGUS_Protocol_Hayflick...md` §1.1a/§7 |
| «Flag late eliminators» + продление imaging в подмножестве | ARGUS-OS1 пилот | ✅ `ARGUS_OS1_observation_windows.md` (M2 flag, M3 продление в подвыборке, M4 апоптоз/Fine–Gray, M7 Heidenhain) |
| В immortalization-линии: заявить горизонт наблюдения (~1000 делений) и non-detection-дисклеймер | Immortalization / ARGUS-OS2 | ✅ уже в `ARGUS_Protocol_Hayflick...md` §1.1a («not detected in window» ≠ «no limit»; горизонт ≥ N поколений или ≥ 6 мес.) |

### Л5. «Счётчик может быть readout, а не cause»
> Альтернативное прочтение — центриольное состояние есть ридаут тех же процессов, что ведут репликативное старение, а не причина — совместимо со всеми текущими данными. OS3 создан именно для рассуждения.

| Действие | Где | Статус |
|---|---|---|
| Пререгистрированное **дерево решений OS3**: перейти к трансплантации ТОЛЬКО если абляция меняет судьбу в определённой доле выживших; иначе — стоп и публикация «permissive» (publishable negative result) | ARGUS-OS3 пререгистрация | ✅ **ДИЗАЙН-ДОК СОЗДАН 2026-11-11**: `LC/MCARA/ARGUS_OS3_decision_tree.md` (Арм A абляция → D1 → Арм B трансплантация → D2 instructive/permissive/null; пороги δ=0.10/BF≥3/success≥60% — ПРЕДЛОЖЕНИЯ для пререгистрации) |
| Каждый грантовый claim — в **фальсифицируемой формулировке** (не «доказано», а «программа создана, чтобы решить») | CIRCBIO-07 / EIC | ⬜ |
| Честная кредит-метка в материалах: «внешний анализ дизайна, не экспериментальное подтверждение» | Marketing/ARGUS | ✅ (в EVIDENCE 2026-11-11) |

---

## Приложение: failure modes §7.2 (дополнительные возражения, закрывать в дизайне)

| Failure mode | Мера в дизайне (по Yao) | Статус |
|---|---|---|
| Фототоксичность/фотобличинг | Go/no-go пилот: депрессия division rate, спад сигнала, hatch rate; фолбэк light-sheet (Keller 2008) | ✅ уже в `ARGUS_Protocol_Hayflick...md` §7 («image on demand», FR-7; контроль V6 пролиферации); фолбэк light-sheet — в OS1/OS2 дизайне |
| Окно наблюдения vs финальная судьба | snapshot-report + flag late eliminators + продление в подмножестве | ✅ `ARGUS_OS1_observation_windows.md` (M1–M7) |
| Survivor bias в абляции | Отдельно отчитывать division success; сравнивать survivors/non-survivors; time-to-event, не пропорции (Gallaud 2014, >30% не делятся) | ✅ `ARGUS_OS3_decision_tree.md` §2/§3 (survivor bias + порог success≥60%) |
| «Старая не деградировала» (counter-аргумент) | Старая мать-центриоль сохраняет/превосходит нуклеацию (Thomas & Meraldi 2024) → scale-дискриминатор: деградация за сотни делений; ридауты tubulin-PTM/Odf2/Cep164 + EM | ✅ `ARGUS_OS2_PTM_readouts.md` §3 (scale-дискриминатор PTM-нагрузка vs функция + EM на эндпоинтах) |
| p53-парадокс амплификации | Супернумерные центриоли активируют p53 и ограничивают пролиферацию (Fava 2017; Shin & Rhee 2021) → «молодые центриоли = бессмертие» НЕ авто-следствие; контроли пролиферации и выживаемости (Schapfl 2024); инвазивность не-клеточный-автономна (Ganier 2018); telomere crisis — тумор-супрессорный барьер (Nassour & Karlseder 2026) | ✅ H3-контроль в `ARGUS_OS2_PTM_readouts.md` + D1-условие «свободно от p53-артефактов» в `ARGUS_OS3_decision_tree.md` |
| Наблюдательный горизонт | Зафиксировать границу; non-detection ≠ absence | ✅ `ARGUS_OS1_observation_windows.md` (M6) + Immortalization §1.1a/§7 |

---

## Где используется
- **ARGUS-OS1/OS3** дизайн-доки (LC/MCARA)
- **Гранты:** CIRCBIO-07, EIC Pathfinder 2026, StemEntropy — как де-риск-секции
- **Статьи:** Immortalization Phenomenon, Centriole Division Counter, Entropy-Reset — уже частично закрывают Л2/Л4
- **Материалы:** Marketing/ARGUS — честная рамка «анализ дизайна, не доказательство»

**Следующий шаг (для Джабы):** решить, какие пункты ⬜ прорабатываем первыми — предлагаю Л5 (дерево решений OS3) и Л1 (PTM-ридауты OS2), т.к. они закрывают ядро каузальности и трансляционности.
