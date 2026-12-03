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
from django.db import transaction
from django.db import IntegrityError
from rest_framework.exceptions import ValidationError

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

    def get_queryset(self):

        queryset = super().get_queryset()

        # 1. 기본 조건 검색 (WHERE)
        # queryset = queryset.filter(view_count=100)

        # 2. 비교 연산자
        # queryset = queryset.filter(view_count__gt=100)   # 초과
        # queryset = queryset.filter(view_count__gte=100)  # 이상
        # queryset = queryset.filter(view_count__lt=100)   # 미만
        # queryset = queryset.filter(view_count__lte=100)  # 이하

        # 3. IN 조건
        # queryset = queryset.filter(id__in=[1, 2, 3])

        # 4. LIKE 검색
        # queryset = queryset.filter(title__contains="Django")
        # queryset = queryset.filter(title__icontains="django")

        # 5. NULL 검색
        # queryset = queryset.filter(author__isnull=True)

        # 6. AND 조건
        # queryset = queryset.filter(
        #     title__contains="Django",
        #     view_count__gte=100
        # )

        # 7. OR 조건 (Q 객체)
        # queryset = queryset.filter(
        #     Q(title__contains="Django") |
        #     Q(view_count__gte=100)
        # )

        # 8. AND, OR 복합 조건
        # queryset = queryset.filter(
        #     (
        #         Q(title__contains="Django") |
        #         Q(title__contains="Python")
        #     ) &
        #     Q(view_count__gte=100)
        # )

        # 9. NOT 조건
        # queryset = queryset.filter(~Q(view_count=0))

        # 10. 조건 제외 (exclude)
        # queryset = queryset.exclude(view_count=0)

        # 11. 정방향 JOIN (Post -> User)
        # 작성자 이름이 admin01인 게시글
        # queryset = queryset.filter(
        #     author__username="admin01"
        # )

        # 12. 역방향 JOIN (Post -> Comment)
        # 댓글에 Python이 포함된 게시글
        # distinct(): 중복 게시글 제거
        # queryset = queryset.filter(
        #     comments__content__contains="Python"
        # ).distinct()

        # 13. 다대다 JOIN (Post -> Tag)
        # Post 모델에 tags 필드가 있어야 사용 가능
        # queryset = queryset.filter(
        #     tags__name="Django"
        # ).distinct()

        # 14. 객체별 집계 (annotate / GROUP BY)
        # 게시글마다 댓글 개수를 계산
        # comment_count라는 임시 속성이 생성됨
        # queryset = queryset.annotate(
        #     comment_count=Count("comments")
        # )

        # 15. 집계 결과를 이용한 검색 (HAVING)
        # 댓글이 3개 이상인 게시글
        # queryset = queryset.annotate(
        #     comment_count=Count("comments")
        # ).filter(comment_count__gte=3)

        # 16. 정렬 (ORDER BY)
        # queryset = queryset.order_by("-view_count")

        # 17. 실제 생성된 SQL 확인
        # print(queryset.query)


        # 20. 필요한 컬럼만 조회
        # print(list(Post.objects.values("id", "title")))

        # 21. Tuple 형태로 조회
        # print(list(Post.objects.values_list("id", "title")))

        # 22. 단일 컬럼 조회
        # print(list(Post.objects.values_list("id", flat=True)))

        # 23. GROUP BY
        # result = Post.objects.values("author_id").annotate(
        #     post_count=Count("id")
        # )
        # print(list(result))

        # 24. HAVING
        # result = Post.objects.values("author_id").annotate(
        #     post_count=Count("id")
        # ).filter(post_count__gte=5)
        # print(list(result))

        # 25. F 객체 (DB 컬럼 직접 연산)
        # 주의: 실제 DB 데이터가 변경되는 코드
        # 목록 조회 API에서는 실행하지 말 것
        # Post.objects.filter(id=1).update(
        #     view_count=F("view_count") + 1
        # )

        # 26. Raw SQL - 모델 객체 반환
        # posts = Post.objects.raw(
        #     "SELECT * FROM board_post WHERE view_count >= %s",
        #     [100]
        # )
        # for post in posts:
        #     print(post.title)

        # 27. Raw SQL - 직접 DB 접근
        # with connection.cursor() as cursor:
        #     cursor.execute(
        #         "SELECT id, title FROM board_post WHERE view_count >= %s",
        #         [100]
        #     )
        #     print(cursor.fetchall())

        return queryset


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


    # def perform_create(self, serializer):

    #     serializer.save(author=self.request.user)    


    def perform_create(self, serializer):

        try:

            with transaction.atomic():

                # 게시글 저장
                post = serializer.save(
                    author=self.request.user
                )

                # 추가 DB 작업이 필요한 경우
                # 이 영역에서 함께 처리하면 됨

                # 강제 롤백 테스트
                # raise ValidationError("강제 오류 발생")

        except IntegrityError as e:

            print(e)

            raise ValidationError(
                "게시글 저장 중 오류가 발생했습니다."
            )        
# 기본 URL 생성 모습
# 전체 조회	GET	/api/board/viewset/posts/
# 상세 조회	GET	/api/board/viewset/posts/1/
# 등록	POST	/api/board/viewset/posts/
# 전체 수정	PUT	/api/board/viewset/posts/1/
# 부분 수정	PATCH	/api/board/viewset/posts/1/
# 삭제	DELETE	/api/board/viewset/posts/1/
# GET /api/board/viewset/posts/?page=1&page_size=10&author=1&search=Django&ordering=-view_count