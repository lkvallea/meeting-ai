# from __future__ import annotations


# from typing import Optional


# def pick_input_file() -> Optional[str]:
#     """
#     Abre un file picker y retorna la ruta seleccionada o None si cancelan.
#     """
#     root = Tk()
#     root.withdraw()  # no mostrar ventana principal
#     root.attributes("-topmost", True)

#     file_path = filedialog.askopenfilename(
#         title="Select meeting input (media or text)",
#         filetypes=[
#             ("All supported", "*.mp4 *.mov *.mp3 *.wav *.m4a *.webm *.mkv *.txt *.md"),
#             ("Media", "*.mp4 *.mov *.mp3 *.wav *.m4a *.webm *.mkv"),
#             ("Text", "*.txt *.md"),
#             ("All files", "*.*"),
#         ],
#     )

#     root.destroy()
#     return file_path or None
