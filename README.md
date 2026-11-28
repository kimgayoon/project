# [Assignment 3] 3D Motion Data Post-Processing

영상: "I Want You Back" (NCT WISH) / MediaPipe BlazePose 3D 추출

## 실행 순서
1. scripts/p1_create_raw_keypoints.py : 영상에서 3D 키포인트 추출
2. scripts/p1_2_post_processing.py    : 제공된 발 높이 보정 적용
3. scripts/p5_smooth_jitter.py        : Savitzky-Golay smoothing (보너스)
4. scripts/p2_compare.py, scripts/p5_plot_wrist.py : 전/후 비교 그래프와 지표
5. scripts/p5_view_smooth.py          : viser로 재생

※ data/ 폴더(raw_videos, raw_keypoints, processed)는 용량 문제로 포함하지 않았습니다.
※ Imgenie 폴더는 이전 프로젝트 파일이며 이 과제와 무관합니다.
