"""42 MiniLibX (MLX) -> Pygame API reference.

This reference covers every function exposed by the uploaded Python MLX wrapper.
It describes the MLX side and the closest Pygame replacement, with important
semantic differences called out.

Target: Pygame 2.x
Install: python -m pip install pygame

IMPORTANT
---------
MLX and Pygame have different programming models:

* MLX uses opaque C pointers for the MLX context, windows, and images.
* Pygame uses Python objects. A pygame.Surface represents both an image and
  the drawing area returned by pygame.display.set_mode().
* MLX registers callbacks with functions such as mlx_key_hook(). Pygame normally
  reads events from pygame.event.get() inside a loop that you write.
* Some MLX functions are X11/MLX-specific and have no exact Pygame equivalent.

"Equivalent" below means the closest way to achieve the same result, not
necessarily a function with the same behavior or arguments.

The MLX descriptions are based on the wrapper supplied with the question.
Pygame API references are linked in the REFERENCES section at the end.
"""


# ---------------------------------------------------------------------------
# API MAP
# ---------------------------------------------------------------------------
# Each entry contains:
#   mlx                 MLX function name and representative arguments
#   mlx_description    What the MLX wrapper function does
#   pygame              Closest Pygame API or coding pattern
#   pygame_description What the Pygame side does
#   equivalence         Direct / close / conceptual / no direct equivalent
#   example             Small Pygame usage example (shown as text)

API_MAP = (
    # INITIALIZATION / CLEANUP
    {
        "group": "Initialization",
        "mlx": "mlx_init()",
        "mlx_description": (
            "Initializes the MiniLibX library and returns an opaque MLX context "
            "pointer. Other MLX calls use this pointer to identify the library "
            "context."
        ),
        "pygame": "pygame.init()",
        "pygame_description": (
            "Initializes the imported Pygame modules (display, font, audio, etc.). "
            "It returns a pair containing the number of successfully initialized "
            "and failed modules. Pygame does not return an MLX-style context pointer."
        ),
        "equivalence": "Close equivalent",
        "example": "pygame.init()",
    },
    {
        "group": "Initialization",
        "mlx": "mlx_release(mlx_ptr)",
        "mlx_description": (
            "Releases the MLX context and its library resources. The wrapper passes "
            "the context pointer created by mlx_init()."
        ),
        "pygame": "pygame.quit()  (or pygame.display.quit())",
        "pygame_description": (
            "pygame.quit() uninitializes all Pygame modules. Use "
            "pygame.display.quit() when you only need to close the display module. "
            "Pygame cleanup does not take an MLX context pointer."
        ),
        "equivalence": "Close equivalent",
        "example": "pygame.quit()",
    },

    # WINDOWS / DISPLAY
    {
        "group": "Window and display",
        "mlx": "mlx_new_window(mlx_ptr, width, height, title)",
        "mlx_description": (
            "Creates a window with the requested dimensions and title. MLX returns "
            "an opaque window pointer (win_ptr), which is passed to later window "
            "operations."
        ),
        "pygame": "pygame.display.set_mode((width, height)); pygame.display.set_caption(title)",
        "pygame_description": (
            "Creates the display window and returns its display Surface. Set the "
            "window title separately with set_caption(). The returned Surface is "
            "the object on which you draw; it is not an opaque window pointer. "
            "For a resizable window, pass flags=pygame.RESIZABLE to set_mode()."
        ),
        "equivalence": "Close equivalent; different return object",
        "example": (
            "screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)\n"
            "pygame.display.set_caption('My window')"
        ),
    },
    {
        "group": "Window and display",
        "mlx": "mlx_clear_window(mlx_ptr, win_ptr)",
        "mlx_description": (
            "Clears the contents of the selected MLX window. The wrapper does not "
            "accept a color argument."
        ),
        "pygame": "screen.fill(color)",
        "pygame_description": (
            "Fills the whole display Surface with a color. Use (0, 0, 0) for a "
            "black clear. Unlike the MLX wrapper, Pygame lets you choose the clear "
            "color. Call pygame.display.flip() after drawing to present the frame."
        ),
        "equivalence": "Close equivalent",
        "example": "screen.fill((0, 0, 0))",
    },
    {
        "group": "Window and display",
        "mlx": "mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)",
        "mlx_description": (
            "Writes one colored pixel at coordinate (x, y) in the selected MLX "
            "window. In common MLX usage, color is a packed hexadecimal RGB value."
        ),
        "pygame": "screen.set_at((x, y), color)  or  pygame.draw.rect(screen, color, (x, y, 1, 1))",
        "pygame_description": (
            "set_at() sets the color of one pixel on a Surface. draw.rect() with "
            "width and height 1 is another way to draw a one-pixel rectangle. "
            "Pygame colors are normally RGB/RGBA tuples, such as (255, 0, 0), "
            "rather than MLX's packed 0xRRGGBB integer."
        ),
        "equivalence": "Direct purpose; color representation differs",
        "example": "screen.set_at((x, y), (255, 0, 0))",
    },
    {
        "group": "Window and display",
        "mlx": "mlx_destroy_window(mlx_ptr, win_ptr)",
        "mlx_description": (
            "Destroys the specified MLX window and releases its window resources."
        ),
        "pygame": "pygame.display.quit()",
        "pygame_description": (
            "Closes/uninitializes the Pygame display. There is no separate Python "
            "window object that must be passed to a destroy function. To close the "
            "whole application, leave the event loop and call pygame.quit()."
        ),
        "equivalence": "Close equivalent",
        "example": "pygame.display.quit()  # or pygame.quit() at application exit",
    },

    # IMAGES / SURFACES
    {
        "group": "Images and pixel data",
        "mlx": "mlx_new_image(mlx_ptr, width, height)",
        "mlx_description": (
            "Allocates a new MLX image of the given dimensions and returns an "
            "opaque image pointer. The wrapper also remembers its height so it can "
            "build a Python memory view later."
        ),
        "pygame": "pygame.Surface((width, height))",
        "pygame_description": (
            "Creates an off-screen image/drawing area called a Surface. For per-pixel "
            "alpha transparency, create it with pygame.SRCALPHA, for example "
            "pygame.Surface((w, h), pygame.SRCALPHA). It is a normal Python object, "
            "not a C pointer."
        ),
        "equivalence": "Direct concept; object model differs",
        "example": "image = pygame.Surface((width, height), pygame.SRCALPHA)",
    },
    {
        "group": "Images and pixel data",
        "mlx": "mlx_get_data_addr(img_ptr)",
        "mlx_description": (
            "Returns a tuple containing a memory view of the image bytes, bits per "
            "pixel, bytes per row (size_line), and the final format/byte-order value "
            "written by the C function. The wrapper's local variable is named "
            "'theformat'; traditional MLX documentation commonly calls this last "
            "value 'endian'. This is low-level pixel-buffer access."
        ),
        "pygame": (
            "surface.get_view('0') / surface.get_buffer(); "
            "surface.get_bitsize(); surface.get_pitch(); "
            "surface.get_masks(); surface.get_shifts()"
        ),
        "pygame_description": (
            "get_view() exposes the Surface pixel buffer; get_bitsize() returns bits "
            "per pixel; get_pitch() returns bytes per row; get_masks()/get_shifts() "
            "describe how color channels are packed. get_view('0') requests a "
            "contiguous byte view and can raise ValueError for a non-contiguous "
            "Surface. get_buffer() also exposes pixel memory and locks the Surface "
            "while the buffer object is alive. Pygame does not return MLX's exact "
            "tuple or promise the same byte layout. For ordinary drawing, prefer "
            "get_at(), set_at(), fill(), blit(), or pygame.PixelArray."
        ),
        "equivalence": "Closest low-level equivalent; pixel formats differ",
        "example": (
            "bits_per_pixel = image.get_bitsize()\n"
            "bytes_per_row = image.get_pitch()\n"
            "pixel_view = image.get_view('0')  # release the view when finished"
        ),
    },
    {
        "group": "Images and pixel data",
        "mlx": "mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)",
        "mlx_description": (
            "Copies/draws an MLX image into a window with its top-left corner at "
            "(x, y)."
        ),
        "pygame": "screen.blit(image, (x, y))",
        "pygame_description": (
            "Draws one Surface onto another Surface. Here, screen is the display "
            "Surface and image is the off-screen Surface. Call flip() or update() "
            "after the frame is drawn."
        ),
        "equivalence": "Direct equivalent in purpose",
        "example": "screen.blit(image, (x, y))",
    },
    {
        "group": "Images and pixel data",
        "mlx": "mlx_destroy_image(mlx_ptr, img_ptr)",
        "mlx_description": (
            "Destroys the MLX image and releases its C-side image memory. The "
            "wrapper also removes its saved height entry."
        ),
        "pygame": "del image  (when no longer referenced)",
        "pygame_description": (
            "Pygame Surface objects are managed by Python memory management. There "
            "is no Surface.destroy() equivalent. Remove references when the image "
            "is no longer needed; the object is reclaimed when it is no longer "
            "referenced. Do not delete a Surface while other code still uses it."
        ),
        "equivalence": "No explicit destroy function",
        "example": "del image",
    },

    # EVENT LOOP / CALLBACKS
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_loop(mlx_ptr)",
        "mlx_description": (
            "Starts the MLX event loop. MLX receives system events and invokes "
            "registered hooks/callbacks. This call normally keeps the program "
            "running until the loop is exited or the window is closed."
        ),
        "pygame": "while running: ...; for event in pygame.event.get(): ...",
        "pygame_description": (
            "Pygame does not provide an MLX-style application loop function. You "
            "write the main loop yourself, retrieve events every frame, update the "
            "game state, draw, present the frame, and optionally limit the frame rate."
        ),
        "equivalence": "Conceptual equivalent; you write the loop",
        "example": (
            "running = True\n"
            "while running:\n"
            "    for event in pygame.event.get():\n"
            "        if event.type == pygame.QUIT:\n"
            "            running = False"
        ),
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_loop_exit(mlx_ptr)",
        "mlx_description": (
            "Requests that the MLX event loop stop. It is intended to be called "
            "while the MLX loop is running."
        ),
        "pygame": "running = False",
        "pygame_description": (
            "In a Pygame loop, use a Boolean flag to stop the while loop. Usually "
            "set it to False when a pygame.QUIT event is received or when your own "
            "game condition says to exit. There is no mlx_ptr-like loop handle."
        ),
        "equivalence": "Conceptual equivalent",
        "example": "if event.type == pygame.QUIT:\n    running = False",
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_mouse_hook(win_ptr, callback, param)",
        "mlx_description": (
            "Registers one mouse-button callback for a window. The wrapper keeps "
            "Python references to the callback and its user parameter so they stay "
            "alive while C may call them. The MLX callback receives mouse-related "
            "values and the supplied parameter."
        ),
        "pygame": "pygame.MOUSEBUTTONDOWN / pygame.MOUSEBUTTONUP events",
        "pygame_description": (
            "Pygame does not register a callback with a window. Read mouse events "
            "from pygame.event.get(). A button event contains event.button and "
            "event.pos (x, y). Call your own function from the event loop when the "
            "event occurs."
        ),
        "equivalence": "Conceptual equivalent; event-driven polling pattern",
        "example": (
            "for event in pygame.event.get():\n"
            "    if event.type == pygame.MOUSEBUTTONDOWN:\n"
            "        mouse_button = event.button\n"
            "        x, y = event.pos\n"
            "        on_mouse_click(mouse_button, x, y)"
        ),
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_key_hook(win_ptr, callback, param)",
        "mlx_description": (
            "Registers a keyboard callback for a window. The callback receives a "
            "key code and the user parameter."
        ),
        "pygame": "pygame.KEYDOWN / pygame.KEYUP events",
        "pygame_description": (
            "Read key events from the event queue. event.key contains the Pygame "
            "key constant, such as pygame.K_ESCAPE. KEYDOWN means a key was pressed; "
            "KEYUP means it was released. Call your own handler from the loop."
        ),
        "equivalence": "Conceptual equivalent; event-driven polling pattern",
        "example": (
            "if event.type == pygame.KEYDOWN:\n"
            "    on_key_press(event.key)\n"
            "    if event.key == pygame.K_ESCAPE:\n"
            "        running = False"
        ),
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_expose_hook(win_ptr, callback, param)",
        "mlx_description": (
            "Registers a callback for an expose event, which indicates that a "
            "window needs to be drawn again (for example, after being uncovered)."
        ),
        "pygame": "pygame.WINDOWEXPOSED (Pygame 2) / pygame.VIDEOEXPOSE",
        "pygame_description": (
            "These events indicate that the display window was exposed and may need "
            "redrawing. In many Pygame programs, the simpler robust approach is to "
            "redraw the complete frame every iteration instead of relying only on "
            "an expose callback."
        ),
        "equivalence": "Closest event equivalent; redraw strategy differs",
        "example": (
            "if event.type == getattr(pygame, 'WINDOWEXPOSED', -1):\n"
            "    redraw_needed = True  # or redraw every frame"
        ),
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_loop_hook(mlx_ptr, callback, param)",
        "mlx_description": (
            "Registers a callback that MLX calls repeatedly while its main loop is "
            "running. It is commonly used for animation or continuous game updates."
        ),
        "pygame": "Call an update function once per iteration of the while loop",
        "pygame_description": (
            "Pygame has no separate loop-hook registration function. Call your "
            "update function yourself once per frame, then draw the updated state. "
            "Use pygame.time.Clock.tick() to limit frame rate if needed."
        ),
        "equivalence": "Conceptual equivalent",
        "example": "while running:\n    update_game()\n    draw_game()",
    },
    {
        "group": "Event loop and callbacks",
        "mlx": "mlx_hook(win_ptr, x_event, x_mask, callback, param)",
        "mlx_description": (
            "Registers a callback for a selected X11 event and event mask. The "
            "wrapper chooses callback argument types based on selected event IDs. "
            "The available MLX wrapper groups key, mouse-button, and mouse-motion "
            "events, among other events."
        ),
        "pygame": (
            "pygame.event.get() with event types such as KEYDOWN, KEYUP, "
            "MOUSEBUTTONDOWN, MOUSEBUTTONUP, MOUSEMOTION, and window events"
        ),
        "pygame_description": (
            "Pygame uses SDL event types rather than X11 event IDs and masks. "
            "Retrieve events from the queue and branch on event.type. There is no "
            "direct x_mask equivalent; filter or ignore event types in your code, "
            "or use pygame.event.set_blocked()/set_allowed() for queue-level filtering."
        ),
        "equivalence": "Conceptual equivalent; X11 masks do not map one-to-one",
        "example": (
            "for event in pygame.event.get():\n"
            "    if event.type == pygame.MOUSEMOTION:\n"
            "        x, y = event.pos\n"
            "    elif event.type == pygame.KEYDOWN:\n"
            "        key = event.key"
        ),
    },

    # TEXT / IMAGE FILES
    {
        "group": "Text and image loading",
        "mlx": "mlx_string_put(mlx_ptr, win_ptr, x, y, color, string)",
        "mlx_description": (
            "Draws a text string directly into a window at the given position and "
            "color."
        ),
        "pygame": "pygame.font.Font(...).render(text, antialias, color) + screen.blit(...) ",
        "pygame_description": (
            "Pygame's Font.render() creates a new Surface containing the text; it "
            "does not draw directly onto the display Surface. Blit that text Surface "
            "at the required position. Initialize the font module first, normally "
            "through pygame.init(). Note that Pygame blits text from its top-left "
            "corner; MLX text placement is commonly treated as a baseline position, "
            "so you may need to adjust the y coordinate."
        ),
        "equivalence": "Direct purpose; requires two Pygame operations",
        "example": (
            "font = pygame.font.SysFont(None, 24)\n"
            "text_image = font.render('Hello', True, (255, 255, 255))\n"
            "screen.blit(text_image, (x, y))"
        ),
    },
    {
        "group": "Text and image loading",
        "mlx": "mlx_xpm_file_to_image(mlx_ptr, filename)",
        "mlx_description": (
            "Loads an XPM image file and returns the image pointer together with "
            "its width and height."
        ),
        "pygame": "pygame.image.load(filename)",
        "pygame_description": (
            "Loads an image file and returns a Surface. Pygame's extended image "
            "support includes XPM on typical builds. Use image.get_size() to get "
            "(width, height). If the format is unsupported, loading raises "
            "pygame.error."
        ),
        "equivalence": "Close equivalent; one loader handles multiple formats",
        "example": "image = pygame.image.load('sprite.xpm').convert_alpha()\nwidth, height = image.get_size()",
    },
    {
        "group": "Text and image loading",
        "mlx": "mlx_png_file_to_image(mlx_ptr, filename)",
        "mlx_description": (
            "Loads a PNG image file and returns the image pointer together with "
            "its width and height."
        ),
        "pygame": "pygame.image.load(filename)",
        "pygame_description": (
            "Loads a PNG image into a Surface. Call convert_alpha() to convert it "
            "to a display-friendly format while preserving per-pixel alpha. Use "
            "get_size() for dimensions. Pygame uses the same image.load() function "
            "for PNG, XPM, and its other supported formats."
        ),
        "equivalence": "Close equivalent",
        "example": "image = pygame.image.load('sprite.png').convert_alpha()\nwidth, height = image.get_size()",
    },

    # MOUSE
    {
        "group": "Mouse",
        "mlx": "mlx_mouse_hide(mlx_ptr)",
        "mlx_description": "Hides the system mouse cursor.",
        "pygame": "pygame.mouse.set_visible(False)",
        "pygame_description": (
            "Hides the mouse cursor. The function returns the previous visibility "
            "state."
        ),
        "equivalence": "Direct equivalent in purpose",
        "example": "pygame.mouse.set_visible(False)",
    },
    {
        "group": "Mouse",
        "mlx": "mlx_mouse_show(mlx_ptr)",
        "mlx_description": "Shows the system mouse cursor.",
        "pygame": "pygame.mouse.set_visible(True)",
        "pygame_description": (
            "Makes the mouse cursor visible again. The function returns the "
            "previous visibility state."
        ),
        "equivalence": "Direct equivalent in purpose",
        "example": "pygame.mouse.set_visible(True)",
    },
    {
        "group": "Mouse",
        "mlx": "mlx_mouse_move(mlx_ptr, x, y)",
        "mlx_description": "Moves the mouse cursor to the requested screen position.",
        "pygame": "pygame.mouse.set_pos((x, y))",
        "pygame_description": (
            "Moves the mouse cursor to the given position. The position is relative "
            "to the display window. The move can generate a MOUSEMOTION event."
        ),
        "equivalence": "Direct equivalent in purpose",
        "example": "pygame.mouse.set_pos((x, y))",
    },
    {
        "group": "Mouse",
        "mlx": "mlx_mouse_get_pos(mlx_ptr)",
        "mlx_description": (
            "Reads the current mouse position and returns a tuple containing the C "
            "function's status value and the x and y coordinates."
        ),
        "pygame": "pygame.mouse.get_pos()",
        "pygame_description": (
            "Returns (x, y), the current cursor position relative to the display "
            "window. It does not return the MLX status value. Keep processing the "
            "Pygame event queue each frame so input state is kept current."
        ),
        "equivalence": "Direct purpose; return values differ",
        "example": "mouse_x, mouse_y = pygame.mouse.get_pos()",
    },

    # KEYBOARD REPEAT
    {
        "group": "Keyboard repeat",
        "mlx": "mlx_do_key_autorepeatoff(mlx_ptr)",
        "mlx_description": (
            "Disables keyboard auto-repeat in the MLX/X11 environment. Holding a "
            "key should not repeatedly generate key-press callbacks from auto-repeat."
        ),
        "pygame": "pygame.key.set_repeat()  or  pygame.key.set_repeat(0)",
        "pygame_description": (
            "Disables Pygame's repeated KEYDOWN events for held keys. Keyboard repeat "
            "is disabled by default when Pygame is initialized. This controls "
            "Pygame's event-repeat behavior, not necessarily every operating-system "
            "keyboard behavior outside the application."
        ),
        "equivalence": "Close equivalent; scope/implementation differ",
        "example": "pygame.key.set_repeat()",
    },
    {
        "group": "Keyboard repeat",
        "mlx": "mlx_do_key_autorepeaton(mlx_ptr)",
        "mlx_description": (
            "Enables keyboard auto-repeat in the MLX/X11 environment. Holding a key "
            "can generate repeated key-press callbacks."
        ),
        "pygame": "pygame.key.set_repeat(delay, interval)",
        "pygame_description": (
            "Enables repeated KEYDOWN events while a key is held. delay is the "
            "milliseconds before the first repeat; interval is the time between "
            "subsequent repeats. Pygame requires timing values rather than providing "
            "a parameter-free 'turn on' function."
        ),
        "equivalence": "Close equivalent; timing must be selected",
        "example": "pygame.key.set_repeat(500, 30)  # delay=500 ms, interval=30 ms",
    },

    # SCREEN INFORMATION
    {
        "group": "Screen information",
        "mlx": "mlx_get_screen_size(mlx_ptr)",
        "mlx_description": (
            "Queries the screen dimensions and returns a tuple containing the C "
            "function's status value, screen width, and screen height."
        ),
        "pygame": "pygame.display.get_desktop_sizes()  or  pygame.display.Info()",
        "pygame_description": (
            "get_desktop_sizes() returns a list of configured desktop sizes, useful "
            "with multiple displays. pygame.display.Info() provides current_w and "
            "current_h for the current video mode, or the desktop mode if called "
            "before set_mode(). These APIs do not return the MLX status value."
        ),
        "equivalence": "Close equivalent; multiple-display behavior differs",
        "example": (
            "desktop_sizes = pygame.display.get_desktop_sizes()\n"
            "info = pygame.display.Info()\n"
            "screen_width, screen_height = info.current_w, info.current_h"
        ),
    },

    # SYNCHRONIZATION
    {
        "group": "Synchronization",
        "mlx": "mlx_do_sync(mlx_ptr)",
        "mlx_description": (
            "Performs an MLX-level synchronization operation. In the X11-based MLX "
            "environment this is associated with synchronizing pending display work."
        ),
        "pygame": "pygame.display.flip() / pygame.display.update()",
        "pygame_description": (
            "flip() presents the complete display Surface; update() presents the "
            "whole Surface or selected rectangles on software displays. These are "
            "the closest normal drawing/presentation operations, but they are not "
            "a guaranteed one-to-one replacement for an X11 synchronization call."
        ),
        "equivalence": "No exact equivalent; closest is display presentation",
        "example": "pygame.display.flip()",
    },
    {
        "group": "Synchronization",
        "mlx": "mlx_sync(mlx_ptr, cmd, img_or_win_ptr)",
        "mlx_description": (
            "Runs an MLX synchronization command on an image or window. The supplied "
            "wrapper defines SYNC_IMAGE_WRITABLE=1, SYNC_WIN_FLUSH=2, and "
            "SYNC_WIN_COMPLETED=3."
        ),
        "pygame": "No direct Pygame equivalent",
        "pygame_description": (
            "Pygame does not expose these MLX synchronization commands. For normal "
            "rendering, finish writing to a Surface and call display.flip() or "
            "display.update(). Pygame manages its own surface/display internals; do "
            "not translate the MLX command integers into guessed Pygame flags."
        ),
        "equivalence": "No direct equivalent",
        "example": "# Draw everything for this frame, then: pygame.display.flip()",
    },
)


# ---------------------------------------------------------------------------
# MLX CONSTANTS THAT DO NOT HAVE PYGAME CONSTANT EQUIVALENTS
# ---------------------------------------------------------------------------
MLX_SYNC_CONSTANTS = {
    "SYNC_IMAGE_WRITABLE": 1,
    "SYNC_WIN_FLUSH": 2,
    "SYNC_WIN_COMPLETED": 3,
}

SYNC_CONSTANTS_NOTE = (
    "These are MLX command identifiers. Pygame does not define matching constants. "
    "Use normal Surface drawing and display.flip()/display.update() instead; do not "
    "pass these integers to Pygame."
)


# The uploaded wrapper also contains a commented-out C declaration for
# mlx_xpm_to_image(). It is not an exposed Python method, so it is not counted
# among the 29 callable wrapper methods above. If you implement that C-level
# operation yourself, the nearest Pygame ideas are pygame.image.frombuffer() or
# constructing a Surface and filling its pixels; there is no direct XPM-data
# pointer API with the same signature.
NOT_EXPOSED_BY_WRAPPER = {
    "mlx_xpm_to_image": {
        "status": "Commented out in the supplied wrapper; not callable through Mlx",
        "closest_pygame_idea": "pygame.image.frombuffer() or pygame.Surface() + pixel writes",
    }
}


# ---------------------------------------------------------------------------
# IMPORTANT CONVERSION NOTES
# ---------------------------------------------------------------------------
CONVERSION_NOTES = {
    "window_pointer_vs_surface": (
        "MLX returns a window pointer. Pygame's display.set_mode() returns the "
        "display Surface. Pass that Surface to fill(), set_at(), blit(), and draw "
        "functions."
    ),
    "image_pointer_vs_surface": (
        "An MLX image pointer becomes a pygame.Surface. Keep the Surface object and "
        "pass it to screen.blit(). There is no explicit destroy_image call."
    ),
    "packed_color": (
        "A common MLX color such as 0xRRGGBB is an integer. Pygame normally accepts "
        "(red, green, blue) or (red, green, blue, alpha). Use mlx_color_to_rgb() "
        "below when porting packed MLX color integers."
    ),
    "callbacks_vs_events": (
        "MLX hooks register callback functions. In Pygame, get events in the loop "
        "and call your own functions based on event.type. Do not wait for events "
        "only once; process the queue every frame."
    ),
    "drawing_and_presenting": (
        "Drawing commands modify a Surface. They do not necessarily make the "
        "result visible immediately. Call pygame.display.flip() once after drawing "
        "the frame, or pygame.display.update(rects) for partial updates on a "
        "software display."
    ),
    "pixel_buffer": (
        "Low-level pixel buffers depend on the Surface's pixel format and row pitch. "
        "Do not assume the byte order or 32-bit layout is identical to MLX. Prefer "
        "Surface methods unless direct buffer access is necessary."
    ),
}


def mlx_color_to_rgb(color: int) -> tuple[int, int, int]:
    """Convert a common MLX 0xRRGGBB integer into a Pygame RGB tuple.

    Example:
        mlx_color_to_rgb(0xFF0000) == (255, 0, 0)

    This helper assumes the usual MLX packed RGB convention. If your project
    uses a different encoding, adjust the conversion accordingly.
    """
    return (
        (color >> 16) & 0xFF,
        (color >> 8) & 0xFF,
        color & 0xFF,
    )


def print_api_map() -> None:
    """Print every MLX function and its closest Pygame equivalent."""
    current_group = None
    for item in API_MAP:
        if item["group"] != current_group:
            current_group = item["group"]
            print(f"\n{'=' * 78}\n{current_group.upper()}\n{'=' * 78}")
        print(f"\nMLX: {item['mlx']}")
        print(f"  MLX description: {item['mlx_description']}")
        print(f"Pygame: {item['pygame']}")
        print(f"  Pygame description: {item['pygame_description']}")
        print(f"  Match: {item['equivalence']}")
        print("  Example:")
        for line in item["example"].splitlines():
            print(f"    {line}")


# ---------------------------------------------------------------------------
# MINIMAL PYGAME TEMPLATE THAT REPLACES THE COMMON MLX PATTERN
# ---------------------------------------------------------------------------
def run_basic_demo() -> None:
    """Run a small Pygame window demonstrating the usual MLX replacements.

    This is a standalone example, not required to use API_MAP. It demonstrates:
      * mlx_init             -> pygame.init
      * mlx_new_window       -> display.set_mode + set_caption
      * mlx_clear_window     -> screen.fill
      * mlx_pixel_put        -> screen.set_at
      * mlx_string_put       -> Font.render + screen.blit
      * mlx_key_hook         -> KEYDOWN event
      * mlx_mouse_hook       -> MOUSEBUTTONDOWN event
      * mlx_loop             -> while running + event.get
      * mlx_loop_exit        -> running = False
      * mlx_destroy_window / mlx_release -> pygame.quit
    """
    try:
        import pygame
    except ImportError as exc:
        raise SystemExit(
            "Pygame is not installed. Install it with: python -m pip install pygame"
        ) from exc

    pygame.init()
    screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    pygame.display.set_caption("MLX to Pygame reference")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 28)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    # Example of a keyboard callback replacement.
                    print("R key pressed")

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                print(f"Mouse button {event.button} at ({x}, {y})")

        # Equivalent to clearing the window before drawing a new frame.
        screen.fill((25, 25, 35))

        # Equivalent to mlx_pixel_put().
        screen.set_at((100, 100), (255, 0, 0))

        # Equivalent to mlx_string_put().
        label = font.render("Press ESC to quit; click to print mouse coordinates.", True, (255, 255, 255))
        screen.blit(label, (30, 30))

        # Present all drawing done during this frame.
        pygame.display.flip()

        # Similar role to a frame timer; limits the loop to about 60 FPS.
        clock.tick(60)

    pygame.quit()


# ---------------------------------------------------------------------------
# REFERENCES
# ---------------------------------------------------------------------------
# Pygame documentation (official):
#   Display:  https://www.pygame.org/docs/ref/display.html
#   Surface:  https://www.pygame.org/docs/ref/surface.html
#   Draw:     https://www.pygame.org/docs/ref/draw.html
#   Event:    https://www.pygame.org/docs/ref/event.html
#   Mouse:    https://www.pygame.org/docs/ref/mouse.html
#   Key:      https://www.pygame.org/docs/ref/key.html
#   Font:     https://www.pygame.org/docs/ref/font.html
#   Image:    https://www.pygame.org/docs/ref/image.html
#   Time:     https://www.pygame.org/docs/ref/time.html
#
# Run this file directly to print the mapping:
#   python mlx_to_pygame_reference.py
#
# Run the sample window instead:
#   python mlx_to_pygame_reference.py --demo


if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        run_basic_demo()
    else:
        print_api_map()
