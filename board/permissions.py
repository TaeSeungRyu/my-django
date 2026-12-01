from rest_framework.permissions import BasePermission


class PostPermission(BasePermission):

    message = "게시글에 대한 접근 권한이 없습니다."

    def has_permission(self, request, view):  # 이 API를 실행할 자격이 있는가
        print("my has_permission : ",self.action)
        if not request.user.is_authenticated:
            return False

        if view.action in ["list", "retrieve"]:
            return request.user.has_perm("board.view_post")

        if view.action == "create":
            return request.user.has_perm("board.add_post")

        # 수정 및 삭제는 객체 권한에서 판단
        if view.action in [
            "update",
            "partial_update",
            "destroy"
        ]:
            return True

        return False

    def has_object_permission(self, request, view, obj):  # 이 특정 데이터를 대상으로 작업할 자격이 있는가
        print("my has_object_permission : ",self.action)
        user = request.user

        if view.action == "retrieve":
            return True

        # 본인 게시글은 수정 및 삭제 허용
        if obj.author_id == user.id:
            return True

        # 타인 게시글 수정 권한
        if view.action in ["update", "partial_update"]:
            return user.has_perm("board.change_post")

        # 타인 게시글 삭제 권한
        if view.action == "destroy":
            return user.has_perm("board.delete_post")

        return False