from flask import jsonify, request
from sqlalchemy.exc import SQLAlchemyError

from database import db
from services.usuario_service import UsuarioService


def usuario_json(usuario):
    return {
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email,
        "setor": usuario.setor
    }


def chamado_resumo_json(chamado):
    return {
        "id": chamado.id,
        "titulo": chamado.titulo,
        "descricao": chamado.descricao,
        "prioridade": chamado.prioridade,
        "status": chamado.status,
        "tecnico": chamado.tecnico,
        "data_abertura": chamado.data_abertura.isoformat(),
        "usuario_id": chamado.usuario_id
    }


class UsuarioController:

    @staticmethod
    def listar_usuarios():
        try:
            usuarios = UsuarioService.listar_usuarios()
            return jsonify([usuario_json(u) for u in usuarios]), 200

        except SQLAlchemyError:
            return jsonify({"erro": "Erro ao listar usuários."}), 500

    @staticmethod
    def criar_usuario():
        try:
            dados = request.get_json() or {}
            usuario = UsuarioService.cadastrar_usuario(dados)

            return jsonify(usuario_json(usuario)), 201

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao salvar usuário."}), 500

    @staticmethod
    def atualizar_usuario(usuario_id):
        try:
            dados = request.get_json() or {}
            usuario = UsuarioService.atualizar_usuario(usuario_id, dados)

            return jsonify(usuario_json(usuario)), 200

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao atualizar usuário."}), 500

    @staticmethod
    def deletar_usuario(usuario_id):
        try:
            UsuarioService.excluir_usuario(usuario_id)
            return "", 204

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao excluir usuário."}), 500

    @staticmethod
    def listar_chamados_do_usuario(usuario_id):
        try:
            chamados = UsuarioService.listar_chamados_do_usuario(usuario_id)

            return jsonify([
                chamado_resumo_json(chamado)
                for chamado in chamados
            ]), 200

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except SQLAlchemyError:
            return jsonify({"erro": "Erro ao buscar chamados do usuário."}), 500
