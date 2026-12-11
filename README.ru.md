[English](README.md) · **Русский**

# claude-solo-studio

[![CI](https://github.com/web-frank/claude-solo-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/web-frank/claude-solo-studio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Шаблон текстовой рабочей папки-конторы для ведения бизнеса в одиночку через Claude Code: структура папок, память по фактам, повторяющиеся задачи на стандартной библиотеке Python и стартовые скиллы. Все примеры вымышленные (Alex / Acme Solo Studio).

<!-- GIF: docs/demo.gif -->

## Как начать за 10 минут

```sh
git clone https://github.com/web-frank/claude-solo-studio.git
cp -r claude-solo-studio/template ~/my-studio
cd ~/my-studio
python3 recurring.py
```

1. Заполните `CLAUDE.md` своими правилами, языком и ограничениями на подтверждение действий.
2. Замените вымышленные примеры в `memory/`, `sales/pipeline.md` и `clients/`.
3. Настройте таблицу расписания в `recurring/tasks.md`.
4. Откройте папку в Claude Code и начните рабочий день.

## Дерево папок (`template/`)

```text
template/
├── CLAUDE.md                 # Правила работы и действия, требующие подтверждения
├── .gitignore                # Исключает .env, ключи, сертификаты
├── recurring.py              # Генератор повторяющихся задач (stdlib Python)
├── recurring/tasks.md        # Таблица правил (daily, weekly, monthly, biweekly)
├── sales/pipeline.md         # Воронка лидов
├── clients/
│   ├── client-a/             # Карточка, условия договора, этапы (без доступов)
│   └── client-b/
├── production/projects.md    # Проекты в работе
├── finance/ledger.csv        # Учёт доходов, расходов и налогового резерва (универсальный)
├── content/calendar.md       # Контент-план
├── notes/tasks.md            # Список задач на день (пополняется recurring.py)
├── research/README.md        # Заметки и исследования
├── playbooks/onboarding.md   # Регламенты
├── memory/
│   ├── MEMORY.md             # Индекс памяти (одна строка на файл)
│   ├── README.md             # Правила хранения, обновления и удаления фактов
│   └── *.md                  # 6 вымышленных заметок со ссылками [[имя]]
└── .claude/skills/
    ├── estimate-hours/       # Оценка часов с буфером 20%
    ├── weekly-review/        # Пятничный обзор задач, воронки и денег
    └── client-message-style/ # Короткие апдейты клиенту в формате Done / Next / Needs
```

## Рабочий день блоками

1. **Утро:** `python3 recurring.py` → прочитать план дня в `notes/tasks.md`.
2. **Производство:** глубокая работа над клиентскими задачами.
3. **Воронка:** ответы лидам, оценки, коммерческие предложения.
4. **Финансы и поддержка:** запись операций в `finance/ledger.csv`, клиентская переписка, проверка бэкапов.
5. **Вечер:** отметить выполненное, обновить или удалить устаревшие факты в `memory/`.

## Безопасность и резервные копии

- **Доступы не хранить в репозитории:** пароли, ключи API, SSH-ключи и реквизиты держите только в менеджере паролей.
- **Не отдавать модели чувствительные данные:** сканы паспортов, пароли, секреты клиентов.
- **Резервные копии:** настройте шифрованный бэкап рабочей папки (Time Machine, restic, Borg или зашифрованный том) и проверяйте восстановление раз в две недели (задача уже есть в `recurring/tasks.md`).

## Чего здесь нет

Это не SaaS, не CRM и не бухгалтерия. Шаблон не отправляет письма, не выставляет юридически значимые счета, не интегрируется с банками и не привязан к налоговому законодательству конкретной страны.

## Документация

- [Идея системы](docs/concept.md)
- [Память по фактам](docs/memory.md)
- [Повторяющиеся задачи](docs/recurring.md)
- [Скиллы Claude Code](docs/skills.md)

## Проверка шаблона

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_template.py
```

## Лицензия

MIT © 2026 Daniel Raskopin.
