"""
FEItv - Plataforma de Informações de Vídeos
Disciplina CCP110 - Profa. Gabriela Biondi
"""

import os

# ── Arquivos de dados ──
ARQUIVO_USUARIOS  = "usuarios.txt"
ARQUIVO_VIDEOS    = "videos.txt"
ARQUIVO_CURTIDAS  = "curtidas.txt"
ARQUIVO_PLAYLISTS = "playlists.txt"


# ════════════════════════════════════════
# FUNÇÕES DE ARQUIVO
# ════════════════════════════════════════

def ler_linhas(arquivo):
    if not os.path.exists(arquivo):
        return []
    with open(arquivo, "r", encoding="utf-8") as f:
        linhas = f.read().splitlines()
    return [l for l in linhas if l.strip() != ""]


def salvar_linhas(arquivo, linhas):
    with open(arquivo, "w", encoding="utf-8") as f:
        for linha in linhas:
            f.write(linha + "\n")


def adicionar_linha(arquivo, linha):
    with open(arquivo, "a", encoding="utf-8") as f:
        f.write(linha + "\n")


# ════════════════════════════════════════
# USUÁRIOS
# ════════════════════════════════════════
# Formato: usuario|senha|email

def usuario_existe(nome):
    for linha in ler_linhas(ARQUIVO_USUARIOS):
        dados = linha.split("|")
        if dados[0] == nome:
            return True
    return False


def cadastrar_usuario():
    print("\n--- Cadastro de Usuário ---")
    nome = input("Nome de usuário: ").strip()
    if nome == "" or usuario_existe(nome):
        print("Nome de usuário inválido ou já existe.")
        return
    senha = input("Senha: ").strip()
    if senha == "":
        print("Senha não pode ser vazia.")
        return
    email = input("E-mail: ").strip()
    adicionar_linha(ARQUIVO_USUARIOS, nome + "|" + senha + "|" + email)
    print("Usuário cadastrado com sucesso!")


def fazer_login():
    print("\n--- Login ---")
    nome = input("Usuário: ").strip()
    senha = input("Senha: ").strip()
    for linha in ler_linhas(ARQUIVO_USUARIOS):
        dados = linha.split("|")
        if dados[0] == nome and dados[1] == senha:
            print("Bem-vindo(a), " + nome + "!")
            return nome
    print("Usuário ou senha incorretos.")
    return None


# ════════════════════════════════════════
# VÍDEOS
# ════════════════════════════════════════
# Formato: id|titulo|genero|ano|descricao|curtidas

def carregar_videos():
    videos = []
    for linha in ler_linhas(ARQUIVO_VIDEOS):
        dados = linha.split("|")
        video = {
            "id":       dados[0],
            "titulo":   dados[1],
            "genero":   dados[2],
            "ano":      dados[3],
            "descricao":dados[4],
            "curtidas": dados[5]
        }
        videos.append(video)
    return videos


def salvar_videos(videos):
    linhas = []
    for v in videos:
        linha = v["id"] + "|" + v["titulo"] + "|" + v["genero"] + "|" + v["ano"] + "|" + v["descricao"] + "|" + v["curtidas"]
        linhas.append(linha)
    salvar_linhas(ARQUIVO_VIDEOS, linhas)


def mostrar_video(v):
    print("  ID      : " + v["id"])
    print("  Título  : " + v["titulo"])
    print("  Gênero  : " + v["genero"])
    print("  Ano     : " + v["ano"])
    print("  Sinopse : " + v["descricao"])
    print("  Curtidas: " + v["curtidas"])
    print()


def buscar_video():
    print("\n--- Buscar Vídeo ---")
    busca = input("Nome do vídeo: ").strip().lower()
    videos = carregar_videos()
    encontrados = 0
    for v in videos:
        if busca in v["titulo"].lower():
            mostrar_video(v)
            encontrados += 1
    if encontrados == 0:
        print("Nenhum vídeo encontrado.")


def criar_videos_iniciais():
    if os.path.exists(ARQUIVO_VIDEOS):
        return
    videos_iniciais = [
        "1|Inception|Ficção Científica|2010|Um ladrão especializado em roubar segredos do subconsciente.|0",
        "2|The Dark Knight|Ação|2008|Batman enfrenta o Coringa em Gotham City.|0",
        "3|Interstellar|Ficção Científica|2014|Uma equipe de astronautas viaja além da galáxia.|0",
        "4|Breaking Bad|Drama|2008|Professor de química se torna fabricante de drogas.|0",
        "5|Stranger Things|Terror|2016|Crianças enfrentam forças sobrenaturais em Hawkins.|0",
        "6|The Office|Comédia|2005|O cotidiano hilário de um escritório americano.|0",
    ]
    salvar_linhas(ARQUIVO_VIDEOS, videos_iniciais)


# ════════════════════════════════════════
# CURTIDAS
# ════════════════════════════════════════
# Formato: usuario|id_video

def ja_curtiu(usuario, id_video):
    for linha in ler_linhas(ARQUIVO_CURTIDAS):
        dados = linha.split("|")
        if dados[0] == usuario and dados[1] == id_video:
            return True
    return False


def curtir_descurtir(usuario):
    print("\n--- Curtir / Descurtir ---")
    id_video = input("ID do vídeo: ").strip()

    videos = carregar_videos()
    video_encontrado = None
    for v in videos:
        if v["id"] == id_video:
            video_encontrado = v

    if video_encontrado is None:
        print("Vídeo não encontrado.")
        return

    if ja_curtiu(usuario, id_video):
        # remove a curtida
        linhas = ler_linhas(ARQUIVO_CURTIDAS)
        novas_linhas = []
        for linha in linhas:
            dados = linha.split("|")
            if not (dados[0] == usuario and dados[1] == id_video):
                novas_linhas.append(linha)
        salvar_linhas(ARQUIVO_CURTIDAS, novas_linhas)

        for v in videos:
            if v["id"] == id_video:
                v["curtidas"] = str(int(v["curtidas"]) - 1)
        salvar_videos(videos)
        print("Curtida removida de '" + video_encontrado["titulo"] + "'.")
    else:
        # adiciona a curtida
        adicionar_linha(ARQUIVO_CURTIDAS, usuario + "|" + id_video)
        for v in videos:
            if v["id"] == id_video:
                v["curtidas"] = str(int(v["curtidas"]) + 1)
        salvar_videos(videos)
        print("Você curtiu '" + video_encontrado["titulo"] + "'!")


# ════════════════════════════════════════
# PLAYLISTS
# ════════════════════════════════════════
# Formato: id_playlist|usuario|nome_playlist|id_video1,id_video2,...

def carregar_playlists():
    playlists = []
    for linha in ler_linhas(ARQUIVO_PLAYLISTS):
        dados = linha.split("|")
        playlist = {
            "id":      dados[0],
            "usuario": dados[1],
            "nome":    dados[2],
            "videos":  dados[3] if dados[3] != "" else ""
        }
        playlists.append(playlist)
    return playlists


def salvar_playlists(playlists):
    linhas = []
    for p in playlists:
        linha = p["id"] + "|" + p["usuario"] + "|" + p["nome"] + "|" + p["videos"]
        linhas.append(linha)
    salvar_linhas(ARQUIVO_PLAYLISTS, linhas)


def proximo_id_playlist(playlists):
    if len(playlists) == 0:
        return "1"
    maior = 0
    for p in playlists:
        if int(p["id"]) > maior:
            maior = int(p["id"])
    return str(maior + 1)


def listar_playlists_usuario(usuario):
    playlists = carregar_playlists()
    minhas = []
    for p in playlists:
        if p["usuario"] == usuario:
            minhas.append(p)
    if len(minhas) == 0:
        print("  Você não tem playlists.")
    else:
        for p in minhas:
            total = 0
            if p["videos"] != "":
                total = len(p["videos"].split(","))
            print("  [" + p["id"] + "] " + p["nome"] + " (" + str(total) + " vídeo(s))")
    return minhas


def criar_playlist(usuario):
    nome = input("Nome da playlist: ").strip()
    if nome == "":
        print("Nome inválido.")
        return
    playlists = carregar_playlists()
    nova = {
        "id":      proximo_id_playlist(playlists),
        "usuario": usuario,
        "nome":    nome,
        "videos":  ""
    }
    playlists.append(nova)
    salvar_playlists(playlists)
    print("Playlist '" + nome + "' criada!")


def renomear_playlist(usuario):
    print("Suas playlists:")
    minhas = listar_playlists_usuario(usuario)
    if len(minhas) == 0:
        return
    id_pl = input("ID da playlist: ").strip()
    playlists = carregar_playlists()
    encontrou = False
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            novo_nome = input("Novo nome: ").strip()
            if novo_nome != "":
                p["nome"] = novo_nome
                encontrou = True
    if encontrou:
        salvar_playlists(playlists)
        print("Playlist renomeada!")
    else:
        print("Playlist não encontrada.")


def excluir_playlist(usuario):
    print("Suas playlists:")
    minhas = listar_playlists_usuario(usuario)
    if len(minhas) == 0:
        return
    id_pl = input("ID da playlist a excluir: ").strip()
    playlists = carregar_playlists()
    novas = []
    excluiu = False
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            excluiu = True
        else:
            novas.append(p)
    if excluiu:
        salvar_playlists(novas)
        print("Playlist excluída!")
    else:
        print("Playlist não encontrada.")


def adicionar_video_playlist(usuario):
    print("Suas playlists:")
    minhas = listar_playlists_usuario(usuario)
    if len(minhas) == 0:
        return
    id_pl  = input("ID da playlist: ").strip()
    id_vid = input("ID do vídeo: ").strip()

    videos = carregar_videos()
    video_ok = False
    for v in videos:
        if v["id"] == id_vid:
            video_ok = True

    if not video_ok:
        print("Vídeo não encontrado.")
        return

    playlists = carregar_playlists()
    encontrou = False
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            encontrou = True
            ids_atuais = p["videos"].split(",") if p["videos"] != "" else []
            if id_vid in ids_atuais:
                print("Vídeo já está na playlist.")
                return
            ids_atuais.append(id_vid)
            p["videos"] = ",".join(ids_atuais)

    if not encontrou:
        print("Playlist não encontrada.")
        return

    salvar_playlists(playlists)
    print("Vídeo adicionado à playlist!")


def remover_video_playlist(usuario):
    print("Suas playlists:")
    minhas = listar_playlists_usuario(usuario)
    if len(minhas) == 0:
        return
    id_pl = input("ID da playlist: ").strip()

    playlists = carregar_playlists()
    playlist_encontrada = None
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            playlist_encontrada = p

    if playlist_encontrada is None:
        print("Playlist não encontrada.")
        return

    if playlist_encontrada["videos"] == "":
        print("Playlist vazia.")
        return

    print("Vídeos na playlist:")
    ids_videos = playlist_encontrada["videos"].split(",")
    todos_videos = carregar_videos()
    for id_v in ids_videos:
        for v in todos_videos:
            if v["id"] == id_v:
                print("  [" + v["id"] + "] " + v["titulo"])

    id_vid = input("ID do vídeo a remover: ").strip()
    if id_vid not in ids_videos:
        print("Vídeo não encontrado na playlist.")
        return

    ids_videos.remove(id_vid)
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            p["videos"] = ",".join(ids_videos)

    salvar_playlists(playlists)
    print("Vídeo removido da playlist!")


def ver_playlist(usuario):
    print("Suas playlists:")
    minhas = listar_playlists_usuario(usuario)
    if len(minhas) == 0:
        return
    id_pl = input("ID da playlist: ").strip()

    playlists = carregar_playlists()
    for p in playlists:
        if p["id"] == id_pl and p["usuario"] == usuario:
            print("\nPlaylist: " + p["nome"])
            if p["videos"] == "":
                print("  Vazia.")
                return
            ids_videos = p["videos"].split(",")
            todos_videos = carregar_videos()
            for id_v in ids_videos:
                for v in todos_videos:
                    if v["id"] == id_v:
                        mostrar_video(v)
            return
    print("Playlist não encontrada.")


def menu_playlists(usuario):
    while True:
        print("\n--- Gerenciar Playlists ---")
        print("1. Criar playlist")
        print("2. Renomear playlist")
        print("3. Excluir playlist")
        print("4. Adicionar vídeo")
        print("5. Remover vídeo")
        print("6. Ver playlist")
        print("0. Voltar")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            criar_playlist(usuario)
        elif opcao == "2":
            renomear_playlist(usuario)
        elif opcao == "3":
            excluir_playlist(usuario)
        elif opcao == "4":
            adicionar_video_playlist(usuario)
        elif opcao == "5":
            remover_video_playlist(usuario)
        elif opcao == "6":
            ver_playlist(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


# ════════════════════════════════════════
# MENU DO USUÁRIO
# ════════════════════════════════════════

def menu_usuario(usuario):
    while True:
        print("\n=== FEItv - Olá, " + usuario + "! ===")
        print("1. Buscar vídeo")
        print("2. Curtir / Descurtir vídeo")
        print("3. Gerenciar playlists")
        print("0. Sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            buscar_video()
        elif opcao == "2":
            curtir_descurtir(usuario)
        elif opcao == "3":
            menu_playlists(usuario)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


# ════════════════════════════════════════
# MENU PRINCIPAL
# ════════════════════════════════════════

def main():
    criar_videos_iniciais()

    while True:
        print("\n=== FEItv ===")
        print("1. Cadastrar usuário")
        print("2. Login")
        print("0. Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            usuario = fazer_login()
            if usuario is not None:
                menu_usuario(usuario)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida.")


main()
