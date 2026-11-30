from rest_framework.permissions import BasePermission


class PostPermission(BasePermission):

    message = "게시글에 대한 접근 권한이 없습니다."

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if view.action in ["list", "retrieve"]:
            return request.user.has_perm("board.view_post")

        if view.action == "create":
            return request.user.has_perm("board.add_post")

        if view.action in ["update", "partial_update"]:
            return request.user.has_perm("board.change_post")

        if view.action == "destroy":
            return request.user.has_perm("board.delete_post")

        return False