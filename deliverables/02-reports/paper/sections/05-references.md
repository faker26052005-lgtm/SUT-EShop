## 5. Tài liệu tham khảo (References)

### 5.1. Bài báo khoa học (Academic Papers)

1. M. Kim, T. Stennett, S. Sinha, and A. Orso, *"AutoRestTest: A Multi-Agent Approach for REST API Testing with Semantic Graphs and LLM-Driven Inputs,"* in *Proceedings of the IEEE/ACM 47th International Conference on Software Engineering (ICSE 2025 Research Track)*, 2025. arXiv:2411.07098. [https://arxiv.org/abs/2411.07098](https://arxiv.org/abs/2411.07098)
2. T. Stennett, M. Kim, S. Sinha, and A. Orso, *"AutoRestTest: A Tool for Automated REST API Testing Using LLMs and MARL,"* in *Proceedings of the IEEE/ACM 47th International Conference on Software Engineering: Companion Proceedings (ICSE-Companion 2025)*, 2025. arXiv:2501.08600. [https://arxiv.org/abs/2501.08600](https://arxiv.org/abs/2501.08600)
3. Z. Hatfield-Dodds and D. Dygalo, *"Schemathesis: Deriving Semantics-Aware Fuzzers from Web API Schemas,"* in *Proceedings of the IEEE/ACM 44th International Conference on Software Engineering: Companion Proceedings (ICSE-Companion 2022)*, 2022. arXiv:2112.10328. [https://arxiv.org/abs/2112.10328](https://arxiv.org/abs/2112.10328)
4. A. Arcuri, *"RESTful API Automated Test Case Generation with EvoMaster,"* *ACM Transactions on Software Engineering and Methodology (TOSEM)*, vol. 28, no. 1, 2019 (công cụ đối chiếu trong đánh giá AutoRestTest).
5. V. Atlidakis, P. Godefroid, and M. Polishchuk, *"RESTler: Stateful REST API Fuzzing,"* in *Proceedings of the IEEE/ACM 41st International Conference on Software Engineering (ICSE 2019)*, pp. 748–758, 2019 (công cụ đối chiếu trong đánh giá AutoRestTest).

### 5.2. Kho mã nguồn, Tài liệu kỹ thuật & Dữ liệu thực nghiệm

- **AutoRestTest Official Repository (SELab, Georgia Tech):** [https://github.com/selab-gatech/autoresttest](https://github.com/selab-gatech/autoresttest)
- **Schemathesis Official Repository & Documentation:** [https://github.com/schemathesis/schemathesis](https://github.com/schemathesis/schemathesis) · [https://schemathesis.io/](https://schemathesis.io/)
- **Swagger PetStore v3 Benchmark Image:** `swaggerapi/petstore3:unstable` ([https://github.com/swagger-api/swagger-petstore](https://github.com/swagger-api/swagger-petstore))
- **Hệ thống mục tiêu & Dữ liệu thực nghiệm `SUT-EShop` (Nhóm 11):**
  - Kho mã nguồn chính: [https://github.com/faker26052005-lgtm/SUT-EShop](https://github.com/faker26052005-lgtm/SUT-EShop)
  - Tài liệu nghiên cứu & kế hoạch triển khai: [API & Contract Testing Paper Research](../materials/API%20&%20Contract%20Testing%20Paper%20Research%204254182b872e80a78545e0ede9c7d57c.md), [paper-implementation-plan.md](../materials/paper-implementation-plan.md), [paper-report-template.md](../materials/paper-report-template.md)
  - Đặc tả API & mã nguồn SUT: [specs/eshop.openapi.yaml](../../../../specs/eshop.openapi.yaml), [specs/api_specification.md](../../../../specs/api_specification.md), [backend/server.js](../../../../backend/server.js), [backend/database.js](../../../../backend/database.js)
  - Cấu hình CI Contract Gate: [.github/workflows/schemathesis-ci.yml](../../../../.github/workflows/schemathesis-ci.yml)
  - Minh chứng thực nghiệm AutoRestTest:
    - Benchmark `features-service`: [report.json](../assets/02-autoresttest/benchmark-features/report.json), [operation_status_codes.json](../assets/02-autoresttest/benchmark-features/operation_status_codes.json), [successful_parameters.json](../assets/02-autoresttest/benchmark-features/successful_parameters.json), [server_errors.json](../assets/02-autoresttest/benchmark-features/server_errors.json)
    - `SUT-EShop` mặc định: [report.json](../assets/02-autoresttest/eshop-default/report.json), [operation_status_codes.json](../assets/02-autoresttest/eshop-default/operation_status_codes.json), [backend-runA.log](../assets/02-autoresttest/eshop-default/backend-runA.log)
    - `SUT-EShop` JWT (`[custom_headers]`): [report.json](../assets/02-autoresttest/eshop-jwt/report.json), [operation_status_codes.json](../assets/02-autoresttest/eshop-jwt/operation_status_codes.json), [backend-runB.log](../assets/02-autoresttest/eshop-jwt/backend-runB.log)
  - Minh chứng thực nghiệm Schemathesis:
    - Benchmark PetStore v3: [run.log](../assets/03-schemathesis/benchmark-petstore/run.log), [JSON](../assets/03-schemathesis/benchmark-petstore/json-20261205T171222Z.json), [JUnit](../assets/03-schemathesis/benchmark-petstore/junit-20261205T171222Z.xml)
    - `SUT-EShop` Ca 1–Ca 4: [Ca 1 run.log](../assets/03-schemathesis/eshop-ca1-baseline/run.log), [Ca 2 run.log](../assets/03-schemathesis/eshop-ca2-stateful/run.log), [Ca 3 run.log](../assets/03-schemathesis/eshop-ca3-breaking-change/run.log), [breaking-change.diff](../assets/03-schemathesis/eshop-ca3-breaking-change/breaking-change.diff), [schemathesis-baseline.json](../assets/03-schemathesis/eshop-ca4-ci/schemathesis-baseline.json), [ci-gate-clean-pass.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-clean-pass.log), [ci-gate-breaking-fail.log](../assets/03-schemathesis/eshop-ca4-ci/ci-gate-breaking-fail.log)