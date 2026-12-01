from rest_framework import viewsets
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAdminUser,
)

from .models import Post
from .serializers import PostSerializer
from .permissions import PostPermission
from .pagination import PostPagination
from rest_framework.filters import (
    SearchFilter,
    OrderingFilter,
)
from django_filters.rest_framework import DjangoFilterBackend

class PostViewSet(viewsets.ModelViewSet):

    queryset = Post.objects.all() # OrderingFilter에 의해 불필요 .order_by("-id")
    serializer_class = PostSerializer
    pagination_class = PostPagination
    permission_classes = [PostPermission]
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ["title", "content"]
    filterset_fields = [
        "author",
        "view_count",
    ]
    ordering_fields = [
        "id",
        "title",
        "created_at",
        "view_count",
    ]
    ordering = ["-id"]    

    # def get_permissions(self):
    #     print("my permission : ",self.action)

    #     # 전체 조회, 상세 조회
    #     if self.action in ["list", "retrieve"]:
    #         return [AllowAny()]

    #     # 등록, 전체 수정, 부분 수정
    #     if self.action in ["create", "update", "partial_update"]:
    #         return [IsAuthenticated()]

    #     # 삭제
    #     if self.action == "destroy":
    #         return [IsAdminUser()]

    #     # 그 외 요청
    #     return [IsAuthenticated()]

    def list(self, request, *args, **kwargs):

        # DB에서 조회된 사용자 정보
        print(request.user.username)

        # JWT 내부 Claim
        if request.auth is not None:
            print(request.auth.get("username"))
            print(request.auth.get("roles"))

        

        return super().list(request, *args, **kwargs)


    def perform_create(self, serializer):

        serializer.save(author=self.request.user)    
# 기본 URL 생성 모습
# 전체 조회	GET	/api/board/viewset/posts/
# 상세 조회	GET	/api/board/viewset/posts/1/
# 등록	POST	/api/board/viewset/posts/
# 전체 수정	PUT	/api/board/viewset/posts/1/
# 부분 수정	PATCH	/api/board/viewset/posts/1/
# 삭제	DELETE	/api/board/viewset/posts/1/
# GET /api/board/viewset/posts/?page=1&page_size=10&author=1&search=Django&ordering=-view_count