\# Свет и Тень — решения и контракты модулей



\## Идея

Кооперативная 2D top-down игра. Игрок 1 — Свет (WASD), Игрок 2 — Тень (стрелки).

Свет активирует световые кнопки и отпугивает теневых мобов.

Тень проходит тёмные зоны и активирует теневые кнопки.

Дверь открывается, когда активны нужные кнопки обоих игроков.

Цель — оба игрока у выхода.



\## Экраны

Меню → Игра → Пауза → Победа/Поражение → Финал.



\## Контракты модулей

\- settings.py — константы, пути, имена слоёв Tiled.

\- level.py — LevelData, load\_level(level\_number, factories).

\- light.py — LightPlayer, LightSwitch, Animation.

\- shadow.py — ShadowPlayer, ShadowSwitch.

\- enemy.py — ShadowEnemy, Coin.

\- door.py — CoopDoor, Zone, ExitPortal.

\- fx.py — GameCamera, Particles, HUD.

\- data.py — calculate\_score, add\_result, top\_results, load\_settings, save\_settings, SoundManager.

\- game.py — GameView.

\- main.py — GameWindow, MenuView, PauseView, ResultView, FinalView.

