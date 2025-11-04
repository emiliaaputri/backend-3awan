from flask import Blueprint
from controllers.menu_controller import get_all_menu, add_menu, update_menu, delete_menu
from controllers.order_controller import get_all_order, add_order, update_order, delete_order
from controllers.detail_order_controller import get_all_detail_order, add_detail_order, update_detail_order, delete_detail_order
from controllers.kategori_controller import get_all_kategori, add_kategori, update_kategori, delete_kategori
web = Blueprint("web", __name__)

# Endpoint API
web.route("/", methods=["GET"])(get_all_menu)
web.route("/menu/insert", methods=["POST"])(add_menu)
web.route("/menu/update/<int:id_menu>", methods=["PUT"])(update_menu)
web.route("/menu/delete/<int:id_menu>", methods=["DELETE"])(delete_menu)

web.route("/order/get", methods=["GET"])(get_all_order)
web.route("/order/insert", methods=["POST"])(add_order)
web.route("/order/update/<int:id_order>", methods=["PUT"])(update_order)
web.route("/order/delete/<int:id_order>", methods=["DELETE"])(delete_order)

web.route("/detail_order/get", methods=["GET"])(get_all_detail_order)
web.route("/detail_order/insert", methods=["POST"])(add_detail_order)
web.route("/detail_order/update/<int:id_detail_order>", methods=["PUT"])(update_detail_order)
web.route("/detail_order/delete/<int:id_detail_order>", methods=["DELETE"])(delete_detail_order)

web.route("/kategori/get", methods=["GET"])(get_all_kategori)
web.route("/kategori/insert", methods=["POST"])(add_kategori)
web.route("/kategori/update/<int:id_kategori>", methods=["PUT"])(update_kategori)
web.route("/kategori/delete/<int:id_kategori>", methods=["DELETE"])(delete_kategori)
