# Pikaboo: Kivy UI and Android Application

I have developed a working memory-matching game engine in Python called **Pikaboo**. The engine has been successfully tested using a CLI frontend.

Your task is to build a polished, child-friendly Kivy frontend and prepare the application for Android APK packaging.

## 1. Important constraints

- Inspect the existing repository and understand the game engine before implementing the UI.
- Reuse my existing `Game`, `Board`, `Card`, and `State` classes.
- Do not rewrite, refactor, or duplicate the existing game logic.
- If an engine modification is absolutely necessary, explain why and ask for approval.
- The application must work completely offline.
- No advertisements, analytics, authentication, backend servers, or network calls.
- Keep the implementation simple and maintainable.

## 2. Game engine integration

The existing engine exposes the following interfaces:

- `Game(config)`
- `game.board.select_card(row, col)`
- `game.board.poll_card_match()`
- `game.board.board`
- `game.board.num_selected`
- `game.board.matches`
- `game.board.num_cards`
- `game.is_finished()`

Each card contains:
- `row`
- `col`
- `symbol_id`
- `symbol_path`
- `state`

Card states:
- `State.HIDDEN`
- `State.REVEALED`
- `State.MATCHED`

The configuration is loaded from `configs.yml`. Existing image assets are available in the assets directory.

## 3. Visual design

Design the application primarily for young children.

- Colourful, playful, polished appearance.
- Pastel backgrounds and vibrant cards.
- Rounded card corners.
- Large, readable text.
- Large touchscreen-friendly controls.
- Smooth and lightweight animations.
- Use the existing image assets instead of emojis.
- Preserve image aspect ratios.
- Responsive layout for different Android screen sizes.
- Portrait orientation.

## 4. Screens

### Home screen
- Large Pikaboo title.
- Attractive decorative elements.
- Large Play button.
- Simple, uncluttered layout.

### Game screen
- Display the configured card grid, currently 4 × 4.
- Hidden cards should display an attractive card-back design.
- Revealed cards should display their corresponding image.
- Matched cards should remain visible with a subtle green highlight.
- Display the move count using `num_selected // 2`.
- Display matched pairs using `matches // 2`.
- Provide a restart button and a home button.

### Victory screen
- Display a cheerful congratulatory message.
- Show the total number of moves.
- Add a lightweight celebration animation.
- Provide Play Again and Home buttons.

## 5. Card interaction

Follow this sequence carefully:

1. When the player taps a hidden card, call `select_card(row, col)`.
2. Refresh the UI to reveal the selected card.
3. When the selection count becomes even, temporarily disable further card input.
4. Keep both selected cards visible for approximately one second.
5. Use Kivy's `Clock.schedule_once()` to call `poll_card_match()`.
6. Refresh the UI based on the updated engine state.
7. Re-enable card input.
8. Check `game.is_finished()` and display the victory screen when appropriate.

Do not use `time.sleep()` or block the Kivy event loop.

Prevent multiple pending matching callbacks. Cancel pending callbacks when restarting or leaving the game screen.

Handle `AlreadySelectedException` gracefully.

The engine must remain the single source of truth for card states and game rules.

## 6. Android packaging

- Create or update `requirements.txt`.
- Create a suitable `buildozer.spec`.
- Set the application title to Pikaboo.
- Include all Python, KV, YAML, PNG, JPG, JPEG and WebP assets required by the application.
- Ensure image and configuration paths work correctly when packaged.
- Verify that the existing image formats are supported on Android.
- Do not request unnecessary Android permissions.
- Provide instructions for running the application locally on Windows.
- Provide instructions for building a debug APK using Buildozer on WSL2 or Linux.
- If the build environment is available, attempt to build the APK.

## 7. Implementation approach

First inspect the repository, then implement the frontend directly.

Keep the UI code separate from the engine. Avoid unnecessary design patterns, abstractions and dependencies.

Run the existing engine tests after implementation and verify that the engine remains unchanged.

The final result should be a complete, playable Kivy application that can be packaged and installed on an Android phone.

## art and music

you can find the symbols (.webp, .png and .jpg) in assets and music in `music/`. Use the art and music. 

## gameplay advices

once all cards are matched, display `play again` button, if they select it, the game begins again but the cards are shuffled.

## Instructions
you can install packaged, make the requirements.txt file with those packages too. 

after writing the code, generate `install_steps.md` explaining how to put the apk in my phone