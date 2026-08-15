from models.usuario import Usuario
from repositories.usuario_repository import UsuarioRepository
from repositories.chamado_repository import ChamadoRepository


class UsuarioService:

    @staticmethod
    def listar_usuarios():
        return UsuarioRepository.listar_todos()

    @staticmethod
    def cadastrar_usuario(dados):
        nome = dados.get("nome")
        email = dados.get("email")
        setor = dados.get("setor")

        if not nome:
            raise ValueError("Nome é obrigatório.")

        if not email:
            raise ValueError("E-mail é obrigatório.")

        if UsuarioRepository.buscar_por_email(email):
            raise ValueError("Não permitir dois usuários com o mesmo e-mail.")

        usuario = Usuario(
            nome=nome,
            email=email,
            setor=setor
        )

        return UsuarioRepository.criar(usuario)

    @staticmethod
    def atualizar_usuario(usuario_id, dados):
        usuario = UsuarioRepository.buscar_por_id(usuario_id)

        if not usuario:
            raise LookupError("Usuário não encontrado.")

        nome = dados.get("nome")
        email = dados.get("email")
        setor = dados.get("setor")

        if not nome:
            raise ValueError("Nome é obrigatório.")

        if not email:
            raise ValueError("E-mail é obrigatório.")

        usuario_email = UsuarioRepository.buscar_por_email(email)

        if usuario_email and usuario_email.id != usuario_id:
            raise ValueError("Não permitir dois usuários com o mesmo e-mail.")

        usuario.nome = nome
        usuario.email = email
        usuario.setor = setor

        UsuarioRepository.atualizar()
        return usuario

    @staticmethod
    def excluir_usuario(usuario_id):
        usuario = UsuarioRepository.buscar_por_id(usuario_id)

        if not usuario:
            raise LookupError("Usuário não encontrado.")

        if ChamadoRepository.contar_por_usuario(usuario_id) > 0:
            raise ValueError(
                "Não permitir excluir um usuário que possua chamados cadastrados."
            )

        UsuarioRepository.deletar(usuario)

    @staticmethod
    def listar_chamados_do_usuario(usuario_id):
        usuario = UsuarioRepository.buscar_por_id(usuario_id)

        if not usuario:
            raise LookupError("Usuário não encontrado.")

        return ChamadoRepository.listar_por_usuario(usuario_id)
