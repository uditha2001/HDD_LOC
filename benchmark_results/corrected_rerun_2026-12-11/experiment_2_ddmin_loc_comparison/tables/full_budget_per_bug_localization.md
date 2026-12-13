| Case | SBFL Formula | Approach | Run status | EXAM | Fault covered | Fault rank | Tie-average rank | Ranked lines | Ranked faulty locations | Raw evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| black_1 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 164 |
| black_1 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 6 |
| black_2 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.025806452 | True | 40 | 24.0 | 930 | black.py:3119 (rank 40); black.py:3120 (rank 41); black.py:3121 (rank 42); black.py:3123 (rank 43); black.py:3124 (rank 44); black.py:3125 (rank 45); black.py:3128 (rank 46); black.py:3130 (rank 47); black.py:3122 (rank 912) | 363 |
| black_2 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.012087912 | True | 20 | 11.0 | 910 | black.py:3128 (rank 20); black.py:3130 (rank 21); black.py:3119 (rank 42); black.py:3120 (rank 43); black.py:3121 (rank 44); black.py:3123 (rank 45); black.py:3124 (rank 46); black.py:3125 (rank 47); black.py:3122 (rank 898) | 16 |
| black_3 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 152 |
| black_3 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 4 |
| tornado_1 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 11 |
| tornado_1 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 4 |
| tornado_2 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 210 | 384.5 | 769 | tornado/http1connection.py:390 (rank 210) | 15 |
| tornado_2 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.503250975 | True | 215 | 387.0 | 769 | tornado/http1connection.py:390 (rank 215) | 8 |
| tornado_3 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500925926 | True | 198 | 270.5 | 540 | tornado/httpclient.py:236 (rank 198); tornado/httpclient.py:238 (rank 540) | 19 |
| tornado_3 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.500927644 | True | 197 | 270.0 | 539 | tornado/httpclient.py:236 (rank 197) | 6 |
| tornado_4 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 12 |
| tornado_4 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 4 |
| youtube-dl_1 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500340832 | True | 11694 | 5872.0 | 11736 | youtube_dl/utils.py:2576 (rank 11694) | 5 |
| youtube-dl_1 | Ochiai | HDD + DDMIN-LOC | TIME_LIMIT | 0.499744376 | True | 11687 | 5865.0 | 11736 | youtube_dl/utils.py:2576 (rank 11687) | 8 |
| youtube-dl_2 | Ochiai | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.000644939 | True | 8 | 7.5 | 11629 | youtube_dl/extractor/common.py:2019 (rank 8); youtube_dl/extractor/common.py:2010 (rank 2201); youtube_dl/extractor/common.py:2011 (rank 2202); youtube_dl/extractor/common.py:2015 (rank 2204); youtube_dl/extractor/common.py:2016 (rank 2205); youtube_dl/extractor/common.py:2017 (rank 2206) | 2 |
| youtube-dl_2 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.000085999 | True | 1 | 1.0 | 11628 | youtube_dl/extractor/common.py:2019 (rank 1); youtube_dl/extractor/common.py:2010 (rank 2162); youtube_dl/extractor/common.py:2011 (rank 2163); youtube_dl/extractor/common.py:2015 (rank 2165); youtube_dl/extractor/common.py:2016 (rank 2166); youtube_dl/extractor/common.py:2017 (rank 2167) | 12 |
| tqdm_1 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 47 |
| tqdm_1 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 7 |
| tqdm_2 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.036656891 | True | 17 | 12.5 | 341 | tqdm/std.py:488 (rank 17); tqdm/utils.py:366 (rank 320); tqdm/utils.py:365 (rank 331); tqdm/std.py:489 (rank 335) | 47 |
| tqdm_2 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.467551622 | True | 196 | 158.5 | 339 | tqdm/std.py:488 (rank 196); tqdm/utils.py:365 (rank 330); tqdm/utils.py:366 (rank 331); tqdm/std.py:489 (rank 335) | 7 |
| luigi_1 | Ochiai | DDMIN-LOC (statement-level) | COMPLETED | 0.022058824 | True | 1 | 1.5 | 68 | luigi/server.py:284 (rank 1); luigi/server.py:282 (rank 62) | 159 |
| luigi_1 | Ochiai | HDD + DDMIN-LOC | COMPLETED | 0.507352941 | True | 60 | 34.5 | 68 | luigi/server.py:282 (rank 60); luigi/server.py:284 (rank 62) | 5 |
| black_1 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 164 |
| black_1 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 6 |
| black_2 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.026881720 | True | 41 | 25.0 | 930 | black.py:3119 (rank 41); black.py:3120 (rank 42); black.py:3121 (rank 43); black.py:3123 (rank 44); black.py:3124 (rank 45); black.py:3125 (rank 46); black.py:3128 (rank 47); black.py:3130 (rank 48); black.py:3122 (rank 912) | 363 |
| black_2 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.012087912 | True | 20 | 11.0 | 910 | black.py:3128 (rank 20); black.py:3130 (rank 21); black.py:3119 (rank 42); black.py:3120 (rank 43); black.py:3121 (rank 44); black.py:3123 (rank 45); black.py:3124 (rank 46); black.py:3125 (rank 47); black.py:3122 (rank 898) | 16 |
| black_3 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 152 |
| black_3 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 4 |
| tornado_1 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 11 |
| tornado_1 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 4 |
| tornado_2 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 210 | 384.5 | 769 | tornado/http1connection.py:390 (rank 210) | 15 |
| tornado_2 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.503250975 | True | 215 | 387.0 | 769 | tornado/http1connection.py:390 (rank 215) | 8 |
| tornado_3 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500925926 | True | 198 | 270.5 | 540 | tornado/httpclient.py:236 (rank 198); tornado/httpclient.py:238 (rank 540) | 19 |
| tornado_3 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.500927644 | True | 197 | 270.0 | 539 | tornado/httpclient.py:236 (rank 197) | 6 |
| tornado_4 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 12 |
| tornado_4 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 4 |
| youtube-dl_1 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500340832 | True | 11694 | 5872.0 | 11736 | youtube_dl/utils.py:2576 (rank 11694) | 5 |
| youtube-dl_1 | Jaccard | HDD + DDMIN-LOC | TIME_LIMIT | 0.499744376 | True | 11687 | 5865.0 | 11736 | youtube_dl/utils.py:2576 (rank 11687) | 8 |
| youtube-dl_2 | Jaccard | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.000644939 | True | 8 | 7.5 | 11629 | youtube_dl/extractor/common.py:2019 (rank 8); youtube_dl/extractor/common.py:2010 (rank 2201); youtube_dl/extractor/common.py:2011 (rank 2202); youtube_dl/extractor/common.py:2015 (rank 2204); youtube_dl/extractor/common.py:2016 (rank 2205); youtube_dl/extractor/common.py:2017 (rank 2206) | 2 |
| youtube-dl_2 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.000085999 | True | 1 | 1.0 | 11628 | youtube_dl/extractor/common.py:2019 (rank 1); youtube_dl/extractor/common.py:2010 (rank 2186); youtube_dl/extractor/common.py:2011 (rank 2187); youtube_dl/extractor/common.py:2015 (rank 2189); youtube_dl/extractor/common.py:2016 (rank 2190); youtube_dl/extractor/common.py:2017 (rank 2191) | 12 |
| tqdm_1 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 47 |
| tqdm_1 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 7 |
| tqdm_2 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.036656891 | True | 17 | 12.5 | 341 | tqdm/std.py:488 (rank 17); tqdm/utils.py:366 (rank 320); tqdm/utils.py:365 (rank 331); tqdm/std.py:489 (rank 335) | 47 |
| tqdm_2 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.467551622 | True | 196 | 158.5 | 339 | tqdm/std.py:488 (rank 196); tqdm/utils.py:365 (rank 330); tqdm/utils.py:366 (rank 331); tqdm/std.py:489 (rank 335) | 7 |
| luigi_1 | Jaccard | DDMIN-LOC (statement-level) | COMPLETED | 0.022058824 | True | 1 | 1.5 | 68 | luigi/server.py:284 (rank 1); luigi/server.py:282 (rank 62) | 159 |
| luigi_1 | Jaccard | HDD + DDMIN-LOC | COMPLETED | 0.507352941 | True | 60 | 34.5 | 68 | luigi/server.py:282 (rank 60); luigi/server.py:284 (rank 62) | 5 |
| black_1 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 164 |
| black_1 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 6 |
| black_2 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.027956989 | True | 42 | 26.0 | 930 | black.py:3119 (rank 42); black.py:3120 (rank 43); black.py:3121 (rank 44); black.py:3123 (rank 45); black.py:3124 (rank 46); black.py:3125 (rank 47); black.py:3128 (rank 48); black.py:3130 (rank 49); black.py:3122 (rank 912) | 363 |
| black_2 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.012087912 | True | 20 | 11.0 | 910 | black.py:3128 (rank 20); black.py:3130 (rank 21); black.py:3119 (rank 43); black.py:3120 (rank 44); black.py:3121 (rank 45); black.py:3123 (rank 46); black.py:3124 (rank 47); black.py:3125 (rank 48); black.py:3122 (rank 898) | 16 |
| black_3 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 152 |
| black_3 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 4 |
| tornado_1 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 11 |
| tornado_1 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 4 |
| tornado_2 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 210 | 384.5 | 769 | tornado/http1connection.py:390 (rank 210) | 15 |
| tornado_2 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.503250975 | True | 215 | 387.0 | 769 | tornado/http1connection.py:390 (rank 215) | 8 |
| tornado_3 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500925926 | True | 198 | 270.5 | 540 | tornado/httpclient.py:236 (rank 198); tornado/httpclient.py:238 (rank 540) | 19 |
| tornado_3 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.500927644 | True | 197 | 270.0 | 539 | tornado/httpclient.py:236 (rank 197) | 6 |
| tornado_4 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 12 |
| tornado_4 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 4 |
| youtube-dl_1 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500340832 | True | 11694 | 5872.0 | 11736 | youtube_dl/utils.py:2576 (rank 11694) | 5 |
| youtube-dl_1 | Tarantula | HDD + DDMIN-LOC | TIME_LIMIT | 0.500340832 | True | 11694 | 5872.0 | 11736 | youtube_dl/utils.py:2576 (rank 11694) | 8 |
| youtube-dl_2 | Tarantula | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.000644939 | True | 8 | 7.5 | 11629 | youtube_dl/extractor/common.py:2019 (rank 8); youtube_dl/extractor/common.py:2010 (rank 2201); youtube_dl/extractor/common.py:2011 (rank 2202); youtube_dl/extractor/common.py:2015 (rank 2204); youtube_dl/extractor/common.py:2016 (rank 2205); youtube_dl/extractor/common.py:2017 (rank 2206) | 2 |
| youtube-dl_2 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.000085999 | True | 1 | 1.0 | 11628 | youtube_dl/extractor/common.py:2019 (rank 1); youtube_dl/extractor/common.py:2010 (rank 2206); youtube_dl/extractor/common.py:2011 (rank 2207); youtube_dl/extractor/common.py:2015 (rank 2209); youtube_dl/extractor/common.py:2016 (rank 2210); youtube_dl/extractor/common.py:2017 (rank 2211) | 12 |
| tqdm_1 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 47 |
| tqdm_1 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 7 |
| tqdm_2 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.045454545 | True | 20 | 15.5 | 341 | tqdm/std.py:488 (rank 20); tqdm/utils.py:366 (rank 320); tqdm/utils.py:365 (rank 331); tqdm/std.py:489 (rank 335) | 47 |
| tqdm_2 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.023598820 | True | 14 | 8.0 | 339 | tqdm/utils.py:365 (rank 14); tqdm/utils.py:366 (rank 15); tqdm/std.py:488 (rank 211); tqdm/std.py:489 (rank 335) | 7 |
| luigi_1 | Tarantula | DDMIN-LOC (statement-level) | COMPLETED | 0.022058824 | True | 1 | 1.5 | 68 | luigi/server.py:284 (rank 1); luigi/server.py:282 (rank 62) | 159 |
| luigi_1 | Tarantula | HDD + DDMIN-LOC | COMPLETED | 0.507352941 | True | 60 | 34.5 | 68 | luigi/server.py:282 (rank 60); luigi/server.py:284 (rank 62) | 5 |
| black_1 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 164 |
| black_1 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.497011952 | True | 154 | 249.5 | 502 | black.py:621 (rank 154); black.py:636 (rank 502) | 6 |
| black_2 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.025806452 | True | 40 | 24.0 | 930 | black.py:3119 (rank 40); black.py:3120 (rank 41); black.py:3121 (rank 42); black.py:3123 (rank 43); black.py:3124 (rank 44); black.py:3125 (rank 45); black.py:3128 (rank 46); black.py:3130 (rank 47); black.py:3122 (rank 912) | 363 |
| black_2 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.012087912 | True | 20 | 11.0 | 910 | black.py:3128 (rank 20); black.py:3130 (rank 21); black.py:3119 (rank 42); black.py:3120 (rank 43); black.py:3121 (rank 44); black.py:3123 (rank 45); black.py:3124 (rank 46); black.py:3125 (rank 47); black.py:3122 (rank 898) | 16 |
| black_3 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 152 |
| black_3 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.227651967 | True | 131 | 191.0 | 839 | black.py:394 (rank 131) | 4 |
| tornado_1 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 11 |
| tornado_1 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.500000000 | True | 1719 | 910.0 | 1820 | tornado/websocket.py:561 (rank 1719); tornado/websocket.py:562 (rank 1820) | 4 |
| tornado_2 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500000000 | True | 210 | 384.5 | 769 | tornado/http1connection.py:390 (rank 210) | 15 |
| tornado_2 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.503250975 | True | 215 | 387.0 | 769 | tornado/http1connection.py:390 (rank 215) | 8 |
| tornado_3 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500925926 | True | 198 | 270.5 | 540 | tornado/httpclient.py:236 (rank 198); tornado/httpclient.py:238 (rank 540) | 19 |
| tornado_3 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.500927644 | True | 197 | 270.0 | 539 | tornado/httpclient.py:236 (rank 197) | 6 |
| tornado_4 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 12 |
| tornado_4 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.500350877 | True | 1323 | 713.0 | 1425 | tornado/web.py:2603 (rank 1323); tornado/web.py:2611 (rank 1324) | 4 |
| youtube-dl_1 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.500340832 | True | 11694 | 5872.0 | 11736 | youtube_dl/utils.py:2576 (rank 11694) | 5 |
| youtube-dl_1 | DStar² | HDD + DDMIN-LOC | TIME_LIMIT | 0.499744376 | True | 11687 | 5865.0 | 11736 | youtube_dl/utils.py:2576 (rank 11687) | 8 |
| youtube-dl_2 | DStar² | DDMIN-LOC (statement-level) | TIME_LIMIT | 0.000644939 | True | 8 | 7.5 | 11629 | youtube_dl/extractor/common.py:2019 (rank 8); youtube_dl/extractor/common.py:2010 (rank 2201); youtube_dl/extractor/common.py:2011 (rank 2202); youtube_dl/extractor/common.py:2015 (rank 2204); youtube_dl/extractor/common.py:2016 (rank 2205); youtube_dl/extractor/common.py:2017 (rank 2206) | 2 |
| youtube-dl_2 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.000085999 | True | 1 | 1.0 | 11628 | youtube_dl/extractor/common.py:2019 (rank 1); youtube_dl/extractor/common.py:2010 (rank 2162); youtube_dl/extractor/common.py:2011 (rank 2163); youtube_dl/extractor/common.py:2015 (rank 2165); youtube_dl/extractor/common.py:2016 (rank 2166); youtube_dl/extractor/common.py:2017 (rank 2167) | 12 |
| tqdm_1 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 47 |
| tqdm_1 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.501730104 | True | 95 | 145.0 | 289 | tqdm/contrib/__init__.py:41 (rank 95) | 7 |
| tqdm_2 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.036656891 | True | 17 | 12.5 | 341 | tqdm/std.py:488 (rank 17); tqdm/utils.py:366 (rank 320); tqdm/utils.py:365 (rank 331); tqdm/std.py:489 (rank 335) | 47 |
| tqdm_2 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.467551622 | True | 196 | 158.5 | 339 | tqdm/std.py:488 (rank 196); tqdm/utils.py:365 (rank 330); tqdm/utils.py:366 (rank 331); tqdm/std.py:489 (rank 335) | 7 |
| luigi_1 | DStar² | DDMIN-LOC (statement-level) | COMPLETED | 0.022058824 | True | 1 | 1.5 | 68 | luigi/server.py:284 (rank 1); luigi/server.py:282 (rank 62) | 159 |
| luigi_1 | DStar² | HDD + DDMIN-LOC | COMPLETED | 0.507352941 | True | 60 | 34.5 | 68 | luigi/server.py:282 (rank 60); luigi/server.py:284 (rank 62) | 5 |
