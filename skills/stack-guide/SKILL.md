---
name: stack-guide
description: Language and framework guidance for writing, testing and reviewing code in any stack, including Rust, Go, TypeScript, Python, Java, Kotlin, Swift, Dart, PHP, Ruby, C#, C++ and SQL. Use when starting work in a codebase, writing idiomatic code or tests in a specific language, or reviewing a diff in it.
---

# Stack guide

## Steps

1. **Detect the stack** from the project's files (see the table). A repo can have several; pick by the files you are changing.
2. **Read what the project already does.** Look at its CLAUDE.md or AGENTS.md, formatter and linter config, CI, and two or three nearby files. The project's conventions win over these guides.
3. **Open only the guide you need.** Patterns for writing, testing for tests, review for a diff. Do not load a whole language folder.
4. **Check versions.** Compare the guide with the versions in the manifest or lockfile. If they differ, trust the official docs for the installed version.
5. **Verify with the project's own commands:** format, lint, type check or compile, then test. Take them from CI or the task runner. Do not guess them.

Other skills often show npm or TypeScript in examples. Translate those commands to the project's own toolchain.

## Guides

| Stack | Detected by | Guides |
|---|---|---|
| Rust | Cargo.toml | [rust-patterns](references/rust/rust-patterns.md), [rust-testing](references/rust/rust-testing.md), [coding-style](references/rust/coding-style.md), [security](references/rust/security.md), [review](references/rust/review.md) |
| Go | go.mod | [golang-patterns](references/go/golang-patterns.md), [golang-testing](references/go/golang-testing.md), [review](references/go/review.md) |
| TypeScript and JavaScript | package.json, tsconfig.json | [error-handling](references/typescript/error-handling.md), [backend-patterns](references/typescript/backend-patterns.md), [nestjs-patterns](references/typescript/nestjs-patterns.md), [prisma-patterns](references/typescript/prisma-patterns.md), [vite-patterns](references/typescript/vite-patterns.md), [bun-runtime](references/typescript/bun-runtime.md), [coding-style](references/typescript/coding-style.md), [patterns](references/typescript/patterns.md), [security](references/typescript/security.md), [testing](references/typescript/testing.md), [review](references/typescript/review.md) |
| React, Next.js and React Native | react, next or expo in package.json | [react-patterns](references/react/react-patterns.md), [react-performance](references/react/react-performance.md), [react-testing](references/react/react-testing.md), [nextjs-turbopack](references/react/nextjs-turbopack.md), [react-native-patterns](references/react/react-native-patterns.md), [review](references/react/review.md) |
| Vue and Nuxt | vue or nuxt in package.json | [vue-patterns](references/vue/vue-patterns.md), [nuxt4-patterns](references/vue/nuxt4-patterns.md), [review](references/vue/review.md) |
| Angular | angular.json | [angular-developer](references/angular/angular-developer/GUIDE.md) |
| Python, Django and FastAPI | pyproject.toml, requirements.txt | [python-patterns](references/python/python-patterns.md), [python-testing](references/python/python-testing.md), [django-patterns](references/python/django-patterns.md), [django-security](references/python/django-security.md), [django-tdd](references/python/django-tdd.md), [django-verification](references/python/django-verification.md), [django-celery](references/python/django-celery/GUIDE.md), [fastapi-patterns](references/python/fastapi-patterns.md), [pytorch-patterns](references/python/pytorch-patterns.md), [review-python](references/python/review-python.md), [review-django](references/python/review-django.md), [review-fastapi](references/python/review-fastapi.md) |
| Java, Spring Boot and Quarkus | pom.xml, build.gradle | [java-coding-standards](references/java/java-coding-standards.md), [jpa-patterns](references/java/jpa-patterns.md), [mybatis-patterns](references/java/mybatis-patterns.md), [springboot-patterns](references/java/springboot-patterns.md), [springboot-security](references/java/springboot-security.md), [springboot-tdd](references/java/springboot-tdd.md), [springboot-verification](references/java/springboot-verification.md), [quarkus-patterns](references/java/quarkus-patterns.md), [quarkus-security](references/java/quarkus-security.md), [quarkus-tdd](references/java/quarkus-tdd.md), [quarkus-verification](references/java/quarkus-verification.md), [review](references/java/review.md) |
| Kotlin, Ktor and Android | build.gradle.kts | [kotlin-patterns](references/kotlin/kotlin-patterns.md), [kotlin-testing](references/kotlin/kotlin-testing.md), [kotlin-coroutines-flows](references/kotlin/kotlin-coroutines-flows.md), [kotlin-ktor-patterns](references/kotlin/kotlin-ktor-patterns.md), [kotlin-exposed-patterns](references/kotlin/kotlin-exposed-patterns.md), [android-clean-architecture](references/kotlin/android-clean-architecture.md), [compose-multiplatform-patterns](references/kotlin/compose-multiplatform-patterns.md), [review](references/kotlin/review.md) |
| Swift and SwiftUI | Package.swift, *.xcodeproj | [swiftui-patterns](references/swift/swiftui-patterns.md), [swift-concurrency-6-2](references/swift/swift-concurrency-6-2.md), [swift-actor-persistence](references/swift/swift-actor-persistence.md), [swift-protocol-di-testing](references/swift/swift-protocol-di-testing.md), [review](references/swift/review.md) |
| Dart and Flutter | pubspec.yaml | [dart-flutter-patterns](references/dart/dart-flutter-patterns.md), [flutter-dart-code-review](references/dart/flutter-dart-code-review.md), [review](references/dart/review.md) |
| PHP and Laravel | composer.json | [laravel-patterns](references/php/laravel-patterns.md), [laravel-security](references/php/laravel-security.md), [laravel-tdd](references/php/laravel-tdd.md), [laravel-verification](references/php/laravel-verification.md), [coding-style](references/php/coding-style.md), [patterns](references/php/patterns.md), [security](references/php/security.md), [testing](references/php/testing.md), [review](references/php/review.md) |
| Ruby and Rails | Gemfile | [rails-patterns](references/ruby/rails-patterns.md), [rails-security](references/ruby/rails-security.md), [coding-style](references/ruby/coding-style.md), [patterns](references/ruby/patterns.md), [security](references/ruby/security.md), [testing](references/ruby/testing.md), [review](references/ruby/review.md) |
| C# and .NET | *.csproj, *.sln | [dotnet-patterns](references/csharp/dotnet-patterns.md), [csharp-testing](references/csharp/csharp-testing.md), [review](references/csharp/review.md) |
| F# | *.fsproj | [fsharp-testing](references/fsharp/fsharp-testing.md), [review](references/fsharp/review.md) |
| C++ | CMakeLists.txt, *.cpp | [cpp-coding-standards](references/cpp/cpp-coding-standards.md), [cpp-testing](references/cpp/cpp-testing.md), [review](references/cpp/review.md) |
| Perl | cpanfile, *.pl | [perl-patterns](references/perl/perl-patterns.md), [perl-security](references/perl/perl-security.md), [perl-testing](references/perl/perl-testing.md) |
| Godot (GDScript) | project.godot | [godot-patterns](references/godot/godot-patterns.md), [godot-testing](references/godot/godot-testing.md), [review](references/godot/review.md) |
| Databases | SQL, migrations or an ORM | [database-migrations](references/data/database-migrations/GUIDE.md), [postgres-patterns](references/data/postgres-patterns.md), [mysql-patterns](references/data/mysql-patterns.md), [redis-patterns](references/data/redis-patterns.md), [clickhouse-io](references/data/clickhouse-io.md), [review](references/data/review.md) |
| Containers and infrastructure | Dockerfile, *.tf, k8s manifests | [docker-patterns](references/infra/docker-patterns.md), [kubernetes-patterns](references/infra/kubernetes-patterns.md), [terraform-patterns](references/infra/terraform-patterns.md) |

## Language not listed

For C, Zig, Elixir, Scala, Lua, shell or anything else:

1. Find the toolchain in the manifest, CI or README: build, format, lint, test.
2. Read the official style guide and the docs for the installed version. Do not rely on memory for APIs.
3. Copy the shape of existing code and tests in the repo.
4. Before writing, answer these from the docs or the code:
   - How are errors reported and passed on?
   - Who owns memory and resources, and when are they released?
   - What is safe to share between threads or tasks?
   - How are absent values represented?
   - How are tests laid out and run?
5. Say in your report that no guide existed and which sources you used.
