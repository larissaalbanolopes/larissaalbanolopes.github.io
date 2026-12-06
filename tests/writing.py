"""Finds writing that the Spec does not allow in site text."""
import re

PROPER_NAMES = [
    "São Paulo", "São Carlos", "Paraná", "Arco Educação", "ENEM", "LGPD", "Pix",
]
PORTUGUESE = set(
    """ainda além aos até bem cada ela ele eles então entre escola escolas esta este
    foi foram isso mais mas meu minha muito muitos não nas nos nós numa onde
    para pela pelo pelos pessoas porque produto produtos professor professores quando
    que quem redação redações sem ser sobre também tem trabalho trabalhos uma voltar você
    baixar currículo contato experiência formação habilidades início olá projeto""".split()
) - {"professor"}
DASHES = re.compile("[‒-―]|&[mn]dash;")


def problems(text):
    found = [f"dash: {text[max(0, m.start() - 20):m.end() + 20]!r}" for m in DASHES.finditer(text)]
    for name in PROPER_NAMES:
        text = text.replace(name, " ")
    for word in re.findall(r"[^\W\d_]+", text):
        if word.lower() in PORTUGUESE or re.search("[ãõçáéíóúâêôà]", word.lower()):
            found.append(f"Portuguese: {word!r}")
    return found
