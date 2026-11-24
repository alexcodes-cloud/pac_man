"""Pygame API subset for a Pac-Man project that can later be ported to 42 MLX.

This reference is based on the supplied 42 Python MLX wrapper. It includes
only Pygame operations with a direct or close counterpart in that wrapper.

Install: python -m pip install pygame
Run:     python pacman_pygame_mlx_compatible.py
"""

# ---------------------------------------------------------------------------
# 1. CORE API: useful for the Pac-Man project
# ---------------------------------------------------------------------------

API = {
    "Setup and window": [
        ("pygame.init()", "mlx_init()",
         "Initialize Pygame modules / initialize the MLX context."),
        ("pygame.display.set_mode((width, height))",
         "mlx_new_window(mlx_ptr, width, height, title)",
         "Create the game window. MLX receives the title in mlx_new_window."),
        ("pygame.display.set_caption(title)", "mlx_new_window(..., title)",
         "Set the title. MLX does this when creating the window, not afterward."),
        ("pygame.quit()", "mlx_release(mlx_ptr)",
         "Shut down the library and release its resources."),
    ],
    "Drawing and images": [
        ("screen.fill(color)", "mlx_clear_window(mlx_ptr, win_ptr)",
         "Clear/fill the drawing target before drawing the next frame."),
        ("screen.set_at((x, y), color)",
         "mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)",
         "Write one pixel. MLX commonly takes 0xRRGGBB; Pygame takes an RGB tuple."),
        ("pygame.Surface((width, height))", "mlx_new_image(mlx_ptr, width, height)",
         "Create an off-screen image/drawing surface."),
        ("pygame.image.load(path)",
         "mlx_png_file_to_image(...) / mlx_xpm_file_to_image(...)",
         "Load an image. Use PNG or XPM for the formats shown in the wrapper."),
        ("screen.blit(image, (x, y))",
         "mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)",
         "Draw an image at a position in the game window."),
        ("del image", "mlx_destroy_image(mlx_ptr, img_ptr)",
         "Release an image. Python uses garbage collection; MLX needs explicit destruction."),
    ],
    "Input and game loop": [
        ("while running: pygame.event.get()", "mlx_loop(mlx_ptr)",
         "Run the event loop. Pygame polls events; MLX runs its own loop."),
        ("event.type == pygame.KEYDOWN", "mlx_key_hook(win_ptr, callback, param)",
         "Handle a key press. Use event.key to identify the key."),
        ("event.type == pygame.KEYUP", "mlx_hook(... key-release event ...)",
         "Handle a key release. The MLX wrapper exposes generic X11 hooks for this."),
        ("event.type == pygame.MOUSEBUTTONDOWN / MOUSEBUTTONUP",
         "mlx_mouse_hook(win_ptr, callback, param)",
         "Handle mouse clicks/releases. Optional for a keyboard-controlled Pac-Man."),
        ("event.type == pygame.MOUSEMOTION",
         "mlx_hook(... motion event ...)",
         "Handle mouse movement. Optional for Pac-Man."),
        ("call update() once per frame", "mlx_loop_hook(mlx_ptr, callback, param)",
         "Run game-update logic repeatedly while the main loop is active."),
        ("running = False", "mlx_loop_exit(mlx_ptr)",
         "Request that the game loop stop."),
        ("event.type == pygame.WINDOWEXPOSED", "mlx_expose_hook(win_ptr, callback, param)",
         "Handle a window expose/redraw event. Usually redraw the full frame each loop."),
        ("event.type == pygame.QUIT", "window-close event + mlx_loop_exit(...)",
         "Handle the user closing the window and stop the game."),
    ],
    "Text and optional mouse support": [
        ("pygame.font.Font(...).render(...) + screen.blit(...) ",
         "mlx_string_put(mlx_ptr, win_ptr, x, y, color, text)",
         "Draw score or messages. Pygame renders text to a Surface; MLX draws text directly."),
        ("pygame.mouse.set_visible(False)", "mlx_mouse_hide(mlx_ptr)",
         "Hide the mouse cursor."),
        ("pygame.mouse.set_visible(True)", "mlx_mouse_show(mlx_ptr)",
         "Show the mouse cursor."),
        ("pygame.mouse.set_pos((x, y))", "mlx_mouse_move(mlx_ptr, x, y)",
         "Move the mouse cursor."),
        ("pygame.mouse.get_pos()", "mlx_mouse_get_pos(mlx_ptr)",
         "Get the cursor position."),
        ("pygame.key.set_repeat(delay, interval)", "mlx_do_key_autorepeaton(mlx_ptr)",
         "Enable key-repeat behavior. Exact timing/configuration differs."),
        ("pygame.key.set_repeat(0)", "mlx_do_key_autorepeatoff(mlx_ptr)",
         "Disable key-repeat behavior."),
        ("pygame.display.Info()", "mlx_get_screen_size(mlx_ptr)",
         "Get screen dimensions. Usually unnecessary for a fixed-size Pac-Man window."),
    ],
}

# Raw pixel access is available in both libraries, but the memory formats differ.
PIXEL_MEMORY = {
    "Pygame": "surface.get_view('0'), surface.get_bitsize(), surface.get_pitch(), surface.get_masks()",
    "MLX": "mlx_get_data_addr(img_ptr) -> (data, bits_per_pixel, size_line, endian)",
    "description": "Use only when directly manipulating image memory. Do not assume the byte layout is identical.",
}

# ---------------------------------------------------------------------------
# 2. PAC-MAN RECOMMENDATIONS
# ---------------------------------------------------------------------------

# Prefer these for a simple, MLX-portable Pac-Man:
# - pygame.init / pygame.quit
# - pygame.display.set_mode / pygame.display.set_caption
# - pygame.event.get with KEYDOWN and KEYUP
# - screen.fill and screen.blit
# - pygame.image.load
# - pygame.font.Font + render + blit, if displaying score/text
# - pygame.display.flip (see the PYGAME-ONLY NOTE below)
#
# Keep positions as simple integer x/y values or grid coordinates.
# Use key events to change the intended direction. Move/update game state in
# the main loop. Use sprite images for Pac-Man, ghosts, walls, dots and maze tiles.
#
# Avoid these if you want the game logic/drawing code to stay MLX-portable:
# - pygame.draw.*       : no matching shape-drawing function in this MLX wrapper
# - pygame.Rect         : no matching rectangle type in this MLX wrapper
# - pygame.time.Clock   : no matching clock/FPS function in this MLX wrapper
# - pygame.sprite.*     : no matching sprite framework in this MLX wrapper
# - pygame.mixer.*      : no audio functions in this MLX wrapper
# - pygame.transform.*  : no matching image-transform functions in this MLX wrapper
# - pygame.display.set_mode flags such as RESIZABLE: not represented by this wrapper
#
# PYGAME-ONLY NOTE:
# Pygame needs pygame.display.flip() (or pygame.display.update()) to present the
# finished frame. The supplied MLX wrapper has no exact equivalent: mlx_do_sync()
# is a synchronization call, not the same presentation API. Keep flip() as a
# small Pygame-specific line at the end of drawing, outside shared game logic.


# ---------------------------------------------------------------------------
# 3. MINIMAL PAC-MAN WINDOW SKELETON
# ---------------------------------------------------------------------------

def run_example():
    """Small Pygame loop using the portable API subset plus required flip()."""
    import pygame

    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption("Pac-Man")

    black = (0, 0, 0)
    running = True
    player_x, player_y = 300, 220
    step = 20

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_LEFT:
                    player_x -= step
                elif event.key == pygame.K_RIGHT:
                    player_x += step
                elif event.key == pygame.K_UP:
                    player_y -= step
                elif event.key == pygame.K_DOWN:
                    player_y += step

        screen.fill(black)
        # Replace this pixel with screen.blit(pacman_image, (player_x, player_y))
        screen.set_at((player_x, player_y), (255, 255, 0))

        pygame.display.flip()  # Pygame-specific frame presentation requirement

    pygame.quit()


def print_reference():
    for section, entries in API.items():
        print(f"\n## {section}")
        for pygame_api, mlx_api, description in entries:
            print(f"\nPygame: {pygame_api}\nMLX:     {mlx_api}\nUse:     {description}")
    print("\n## Raw pixel memory")
    for key, value in PIXEL_MEMORY.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        run_example()
    else:
        print_reference()
