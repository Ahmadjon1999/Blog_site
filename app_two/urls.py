from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    # --- HTML Sahifalar uchun (Brauzerda ochiladigan) ---
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    path("page/signin/", TemplateView.as_view(template_name="signin.html"), name="signin-page"),
    path("page/signup/", TemplateView.as_view(template_name="signup.html"), name="signup-page"),
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path("page/post_create/", TemplateView.as_view(template_name="post_create.html"), name="post-create-page"),
    path("page/post/<int:pk>/", TemplateView.as_view(template_name="detail.html"), name="post-detail-page"),
    path("page/profile/", TemplateView.as_view(template_name="profile.html"), name="profile-page"),

    # --- Sizning o'zingizning API URL'laringiz (O'zgarishsiz qoladi) ---
    path("signup/", views.SignUp.as_view()),
    path("signin/", views.SignIn.as_view()),
    path("signOut/", views.SignOut.as_view()),

    path("profile/", views.Profile.as_view()),
    path("profile_update/", views.UpdateUser.as_view()),

    path("post_list/", views.PostListView.as_view()),
    path("post_detail/<int:pk>/", views.PostDetailView.as_view()),

    path("post_search/", views.SearchPosts.as_view()),

    path("comments/", views.CommentListView.as_view()),
    path("posts/comments/<int:pk>/", views.CommentListView.as_view()),
    path("comments/<int:pk>/", views.CommentDetailView.as_view()),

    path("like/<int:pk>/", views.LikeView.as_view()),
]


