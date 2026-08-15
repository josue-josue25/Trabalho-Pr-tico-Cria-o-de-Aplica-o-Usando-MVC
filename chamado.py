from flask import jsonify, request
from sqlalchemy.exc import SQLAlchemyError

from database import db
from services.chamado_service import ChamadoService


def chamado_json(chamado):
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


class ChamadoController:

    @staticmethod
    def listar_chamados():
        try:
            chamados = ChamadoService.listar_chamados()
            return jsonify([chamado_json(c) for c in chamados]), 200

        except SQLAlchemyError:
            return jsonify({"erro": "Erro ao listar chamados."}), 500

    @staticmethod
    def criar_chamado():
        try:
            dados = request.get_json() or {}
            chamado = ChamadoService.cadastrar_chamado(dados)

            return jsonify(chamado_json(chamado)), 201

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao salvar chamado."}), 500

    @staticmethod
    def atualizar_chamado(chamado_id):
        try:
            dados = request.get_json() or {}
            chamado = ChamadoService.atualizar_chamado(chamado_id, dados)

            return jsonify(chamado_json(chamado)), 200

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao atualizar chamado."}), 500

    @staticmethod
    def deletar_chamado(chamado_id):
        try:
            ChamadoService.excluir_chamado(chamado_id)
            return "", 204

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao excluir chamado."}), 500

    @staticmethod
    def iniciar_atendimento(chamado_id):
        try:
            chamado = ChamadoService.iniciar_atendimento(chamado_id)
            return jsonify(chamado_json(chamado)), 200

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao iniciar atendimento."}), 500

    @staticmethod
    def encerrar_chamado(chamado_id):
        try:
            chamado = ChamadoService.encerrar_chamado(chamado_id)
            return jsonify(chamado_json(chamado)), 200

        except LookupError as erro:
            return jsonify({"erro": str(erro)}), 404

        except ValueError as erro:
            return jsonify({"erro": str(erro)}), 400

        except SQLAlchemyError:
            db.session.rollback()
            return jsonify({"erro": "Erro ao encerrar chamado."}), 500

    @staticmethod
    def listar_abertos():
        try:
            chamados = ChamadoService.listar_abertos()
            return jsonify([chamado_json(c) for c in chamados]), 200

        except SQLAlchemyError:
            return jsonify({"erro": "Erro ao listar chamados abertos."}), 500

    @staticmethod
    def listar_prioridade_alta():
        try:
            chamados = ChamadoService.listar_prioridade_alta()
            return jsonify([chamado_json(c) for c in chamados]), 200

        except SQLAlchemyError:
            return jsonify(
                {"erro": "Erro ao listar chamados de prioridade alta."}
            ), 500

    @staticmethod
    def obter_estatisticas():
        try:
            return jsonify(ChamadoService.obter_estatisticas()), 200

        except SQLAlchemyError:
            return jsonify({"erro": "Erro ao gerar estatísticas."}), 500
