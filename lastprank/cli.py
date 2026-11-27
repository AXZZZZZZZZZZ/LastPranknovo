import sys

from . import __version__, autostart

AJUDA = """LastPrank {v}

Uso:
  lastprank              abre o jogo (janela com piadas)
  lastprank run          pegadinha: abre uma aba do Chrome a cada 10s (sem janela)
  lastprank stop         para a pegadinha
  lastprank autostart on     inicia junto com o PC
  lastprank autostart off    remove do início do PC
  lastprank autostart status mostra se está ativo
  lastprank --version
"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)

    if not args:
        from .game import jogar
        jogar()
        return 0

    if args[0] == "run":  # usado pelo autostart: sem janela
        from .pegadinha import rodar
        rodar()
        return 0

    if args[0] == "stop":
        from .pegadinha import parar
        print("Pegadinha parada." if parar() else "Nenhuma pegadinha rodando.")
        return 0

    if args[0] in ("-h", "--help", "help"):
        print(AJUDA.format(v=__version__))
        return 0

    if args[0] in ("-v", "--version"):
        print(__version__)
        return 0

    if args[0] == "autostart" and len(args) > 1:
        if args[1] == "on":
            autostart.ativar()
            print("LastPrank vai iniciar junto com o PC.")
        elif args[1] == "off":
            autostart.desativar()
            print("Início automático removido.")
        elif args[1] == "status":
            print("ativo" if autostart.ativo() else "desativado")
        else:
            print(AJUDA.format(v=__version__))
            return 1
        return 0

    print(AJUDA.format(v=__version__))
    return 1


if __name__ == "__main__":
    sys.exit(main())
