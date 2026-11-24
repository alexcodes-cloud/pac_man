"""Compact 42 MiniLibX -> Pygame reference (based on the supplied Python wrapper).

Install: python -m pip install pygame
Run:     python mlx_to_pygame_reference.py

MLX uses C pointers and registered callbacks. Pygame uses Python objects
(Surfaces) and a user-written event loop. Equivalents below match the purpose,
not necessarily the exact behavior or arguments.
"""

# Each entry: (MLX function, MLX purpose, Pygame equivalent, Pygame purpose, example)
API = {
    "Initialization": [
        ("mlx_init()", "Initializes MLX; returns its context pointer.",
         "pygame.init()", "Initializes imported Pygame modules; no context pointer.", "pygame.init()"),
        ("mlx_release(mlx_ptr)", "Releases the MLX context and its resources.",
         "pygame.quit()", "Uninitializes all Pygame modules.", "pygame.quit()"),
    ],
    "Window and display": [
        ("mlx_new_window(mlx_ptr, w, h, title)", "Creates a window and returns its window pointer.",
         "pygame.display.set_mode((w, h)); pygame.display.set_caption(title)",
         "Creates the display Surface and sets the title.",
         "screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)\npygame.display.set_caption('Game')"),
        ("mlx_clear_window(mlx_ptr, win_ptr)", "Clears the selected window.",
         "screen.fill(color)", "Fills the display Surface with a color.", "screen.fill((0, 0, 0))"),
        ("mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)", "Draws one pixel; MLX commonly uses packed 0xRRGGBB.",
         "screen.set_at((x, y), color)", "Sets one pixel using an RGB/RGBA tuple.", "screen.set_at((x, y), (255, 0, 0))"),
        ("mlx_destroy_window(mlx_ptr, win_ptr)", "Destroys the selected MLX window.",
         "pygame.display.quit()", "Closes the display; use pygame.quit() to end the app.", "pygame.display.quit()"),
    ],
    "Images and pixel data": [
        ("mlx_new_image(mlx_ptr, w, h)", "Allocates an image and returns its pointer.",
         "pygame.Surface((w, h))", "Creates an off-screen image Surface; use SRCALPHA for per-pixel alpha.",
         "image = pygame.Surface((w, h), pygame.SRCALPHA)"),
        ("mlx_get_data_addr(img_ptr)", "Returns pixel bytes, bits-per-pixel, row size, and format/endian info.",
         "Surface.get_view('0'), get_bitsize(), get_pitch(), get_masks()", "Exposes pixel memory and format details; byte layout is not guaranteed to match MLX.",
         "pixels = image.get_view('0')\nbpp = image.get_bitsize()\nrow_bytes = image.get_pitch()"),
        ("mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)", "Draws an image in a window at (x, y).",
         "screen.blit(image, (x, y))", "Copies an image Surface onto the display Surface.", "screen.blit(image, (x, y))"),
        ("mlx_destroy_image(mlx_ptr, img_ptr)", "Frees the MLX image and its C memory.",
         "del image", "No explicit destroy method; Python reclaims an unreferenced Surface.", "del image"),
    ],
    "Event loop and callbacks": [
        ("mlx_loop(mlx_ptr)", "Starts MLX's event loop and dispatches registered hooks.",
         "while running: ... pygame.event.get()", "Write the main loop; process events, update, draw, and present each frame.",
         "while running:\n    for event in pygame.event.get():\n        if event.type == pygame.QUIT:\n            running = False"),
        ("mlx_loop_exit(mlx_ptr)", "Requests that the MLX loop stop.",
         "running = False", "Set the loop condition to False to exit your Pygame loop.", "if event.type == pygame.QUIT:\n    running = False"),
        ("mlx_mouse_hook(win_ptr, callback, param)", "Registers a mouse-button callback for a window.",
         "pygame.MOUSEBUTTONDOWN / MOUSEBUTTONUP", "Handle mouse button events in the event loop; read event.button and event.pos.",
         "if event.type == pygame.MOUSEBUTTONDOWN:\n    button = event.button\n    x, y = event.pos"),
        ("mlx_key_hook(win_ptr, callback, param)", "Registers a keyboard callback.",
         "pygame.KEYDOWN / pygame.KEYUP", "Handle key press/release events; event.key is the key constant.",
         "if event.type == pygame.KEYDOWN:\n    key = event.key"),
        ("mlx_expose_hook(win_ptr, callback, param)", "Calls a callback when the window needs to be redrawn.",
         "pygame.WINDOWEXPOSED", "Closest expose event in Pygame 2; commonly redraw the whole frame every loop instead.",
         "if event.type == pygame.WINDOWEXPOSED:\n    redraw()"),
        ("mlx_loop_hook(mlx_ptr, callback, param)", "Registers a callback repeated during the MLX loop.",
         "Call update() in the main loop", "Run update logic once per frame; use Clock.tick() to cap FPS.",
         "while running:\n    update()\n    draw()\n    clock.tick(60)"),
        ("mlx_hook(win_ptr, x_event, x_mask, callback, param)", "Registers a callback for an X11 event and mask.",
         "pygame.event.get() + event.type", "Branch on SDL/Pygame event types; X11 event IDs and masks do not map directly.",
         "if event.type == pygame.MOUSEMOTION:\n    x, y = event.pos\nelif event.type == pygame.KEYDOWN:\n    key = event.key"),
    ],
    "Text and image loading": [
        ("mlx_string_put(mlx_ptr, win_ptr, x, y, color, text)", "Draws text at a window position.",
         "Font.render() + screen.blit()", "Render text to a Surface, then blit it; y-position may need adjustment because MLX often uses a baseline.",
         "font = pygame.font.SysFont(None, 24)\nlabel = font.render('Hello', True, (255, 255, 255))\nscreen.blit(label, (x, y))"),
        ("mlx_xpm_file_to_image(mlx_ptr, filename)", "Loads an XPM file; returns image pointer, width, and height.",
         "pygame.image.load(filename)", "Loads a supported image format into a Surface; use get_size() for dimensions.",
         "image = pygame.image.load('sprite.xpm').convert_alpha()\nw, h = image.get_size()"),
        ("mlx_png_file_to_image(mlx_ptr, filename)", "Loads a PNG file; returns image pointer, width, and height.",
         "pygame.image.load(filename)", "Loads PNG into a Surface; convert_alpha() preserves transparency.",
         "image = pygame.image.load('sprite.png').convert_alpha()\nw, h = image.get_size()"),
    ],
    "Mouse": [
        ("mlx_mouse_hide(mlx_ptr)", "Hides the system cursor.",
         "pygame.mouse.set_visible(False)", "Hides the cursor; returns its previous visibility.", "pygame.mouse.set_visible(False)"),
        ("mlx_mouse_show(mlx_ptr)", "Shows the system cursor.",
         "pygame.mouse.set_visible(True)", "Shows the cursor; returns its previous visibility.", "pygame.mouse.set_visible(True)"),
        ("mlx_mouse_move(mlx_ptr, x, y)", "Moves the cursor to (x, y).",
         "pygame.mouse.set_pos((x, y))", "Moves the cursor relative to the display window.", "pygame.mouse.set_pos((x, y))"),
        ("mlx_mouse_get_pos(mlx_ptr)", "Returns status and current mouse coordinates.",
         "pygame.mouse.get_pos()", "Returns (x, y) relative to the display window; no status value.", "x, y = pygame.mouse.get_pos()"),
    ],
    "Keyboard repeat": [
        ("mlx_do_key_autorepeatoff(mlx_ptr)", "Disables MLX/X11 key auto-repeat.",
         "pygame.key.set_repeat(0)", "Disables repeated KEYDOWN events; this is Pygame's default.", "pygame.key.set_repeat(0)"),
        ("mlx_do_key_autorepeaton(mlx_ptr)", "Enables MLX/X11 key auto-repeat.",
         "pygame.key.set_repeat(delay, interval)", "Repeats KEYDOWN while held, after delay and at interval (milliseconds).", "pygame.key.set_repeat(500, 30)"),
    ],
    "Screen information": [
        ("mlx_get_screen_size(mlx_ptr)", "Returns status, screen width, and screen height.",
         "pygame.display.get_desktop_sizes() / pygame.display.Info()", "Gets desktop sizes or current display dimensions; no MLX status value.",
         "info = pygame.display.Info()\nw, h = info.current_w, info.current_h"),
    ],
    "Synchronization": [
        ("mlx_do_sync(mlx_ptr)", "Synchronizes pending MLX/X11 display work.",
         "pygame.display.flip() / pygame.display.update()", "Presents the full frame or selected display regions; not an exact X11 sync replacement.",
         "pygame.display.flip()"),
        ("mlx_sync(mlx_ptr, cmd, img_or_win_ptr)", "Runs an MLX sync command on an image/window.",
         "No direct equivalent", "Pygame has no matching sync commands; draw to Surfaces then call flip() or update().", "pygame.display.flip()"),
    ],
}

MLX_SYNC_CONSTANTS = {"SYNC_IMAGE_WRITABLE": 1, "SYNC_WIN_FLUSH": 2, "SYNC_WIN_COMPLETED": 3}
# mlx_xpm_to_image() is commented out in the supplied wrapper, so it is not callable.


def mlx_color_to_rgb(color: int) -> tuple[int, int, int]:
    """Convert a common MLX 0xRRGGBB color integer to a Pygame RGB tuple."""
    return ((color >> 16) & 255, (color >> 8) & 255, color & 255)


def print_reference() -> None:
    """Print the complete compact API mapping."""
    for group, entries in API.items():
        print(f"\n## {group}")
        for mlx, mlx_desc, pg, pg_desc, example in entries:
            print(f"\n{mlx}\n  MLX: {mlx_desc}\n  Pygame: {pg}\n  Pygame: {pg_desc}\n  Example:\n    {example.replace(chr(10), chr(10) + '    ')}")


if __name__ == "__main__":
    print_reference()
