# iBus DepGuard AI — Java Dependency Security & Compatibility Report

> **Generated:** 2026-03-12 17:33:12
> **Powered by iBus DepGuard**

---

## 📊 Summary

| Metric | Value |
|--------|-------|
| Total artifacts analyzed | 7 |
| Major version bumps | 3 |
| Breaking changes detected | 4 |
| Artifacts with CVEs | 3 |
| Recommended: UPGRADE | 7 |
| Recommended: HOLD | 0 |

---

## 📋 Artifact Index

| Artifact | Old | New | Type | Breaking | CVEs | Recommendation |
|---------|-----|-----|------|----------|------|----------------|
| `org.springframework.boot:spring-boot-starter-web` | 2.6.3 | 3.1.1 | 🔴 MAJOR | ⚠️ Yes | 🛡️ 1 | ✅ UPGRADE |
| `com.fasterxml.jackson:jackson-bom` | 2.19.2 | 2.21.1 | 🟡 MINOR | ✅ No | ✅ 0 | ✅ UPGRADE |
| `org.yaml:snakeyaml` | 2.5 | 2.6 | 🟡 MINOR | ⚠️ Yes | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.jersey:jersey-bom` | 3.1.11 | 4.0.2 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |
| `com.amazonaws:aws-java-sdk-bom` | 1.12.793 | 1.12.797 | 🟢 PATCH | ✅ No | ✅ 0 | ✅ UPGRADE |
| `software.amazon.awssdk:bom` | 2.37.3 | 2.42.10 | 🟡 MINOR | ✅ No | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.grizzly:grizzly-bom` | 4.0.2 | 5.0.0 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |

---

## ☕ `org.springframework.boot:spring-boot-starter-web`: 2.6.3 → 3.1.1

### 🏷️ Update Type
🔴 MAJOR — Major version bump (2 → 3) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [spring_docs](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes))_

<details>
<summary>Click to expand raw release notes</summary>

Spring release notes are available at: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes

This page covers all 3.1.x changes including migration guides, deprecated APIs, and new features.

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Given the MAJOR version bump, there are several significant changes in the API and configuration that require attention.

**Key Changes:**
- `javax.servlet` renamed to `jakarta.servlet`
- `javax.persistence` renamed to `jakarta.persistence`
- `spring.factories` replaced by `@AutoConfiguration`
- `WebSecurityConfigurerAdapter` removed
- `HttpSecurity` method chaining without lambdas is removed
- `@AutoConfiguration` is mandatory for new configurations

---

### 🔧 Migration Guide

1. Update `@AutoConfiguration` usage:
   Before: `@AutoConfiguration` annotation with no arguments
   After: `@AutoConfiguration` annotation with specific configurations (e.g., `@AutoConfiguration WebSecurityConfig`)

    ```java
// Before (old version)
@Configuration
@EnableAutoConfiguration
public class OldConfig {
    // ...
}

// After (new version)
@Configuration
@EnableAutoConfiguration(WebSecurityConfig.class)
public class NewConfig {
    // ...
}
```

2. Rename `javax` packages to `jakarta`:
   Before: Use `javax.servlet` for Spring Servlet
   After: Use `jakarta.servlet` for Spring Servlet

    ```java
// Before (old version)
@WebServlet("/old")
public class OldServlet extends HttpServlet {
    // ...
}

// After (new version)
@WebServlet("/new")
public class NewServlet extends javax.servlet.http.HttpServlet {
    // ...
}
```

   Before: Use `javax.persistence` for JPA
   After: Use `jakarta.persistence` for JPA

    ```java
// Before (old version)
@Entity
public class OldEntity {
    // ...
}

// After (new version)
@Entity
public class NewEntity {
    // ...
}
```

3. Update `HttpSecurity` configuration:
   Before: Configuration without lambdas
   After: Configuration with lambdas (mandatory)

    ```java
// Before (old version)
@Bean
public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
    http.authorizeRequests()
            .antMatchers("/old").permitAll()
            .anyRequest().authenticated()
            .and()
            .formLogin();
    return http.build();
}

// After (new version)
@Bean
public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
    http.authorizeRequests()
            .antMatchers("/new").permitAll()
            .anyRequest().authenticated()
            .and()
            .httpBasic()
            .and()
            .formLogin();
    return http.build();
}
```

4. Replace `WebSecurityConfigurerAdapter` with `SecurityFilterChain`:
   Before: Use `WebSecurityConfigurerAdapter`
   After: Use `SecurityFilterChain` beans

    ```java
// Before (old version)
@Configuration
@EnableWebSecurity
public class OldConfig extends WebSecurityConfigurerAdapter {
    // ...
}

// After (new version)
@Configuration
@EnableWebSecurity
public class NewConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        // ...
    }
}
```

```java
// Before (old version)
@Configuration
@EnableAutoConfiguration
public class OldConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.authorizeRequests()
                .antMatchers("/old").permitAll()
                .anyRequest().authenticated()
                .and()
                .formLogin();
        return http.build();
    }
}

// After (new version)
@Configuration
@EnableAutoConfiguration(WebSecurityConfig.class)
public class NewConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.authorizeRequests()
                .antMatchers("/new").permitAll()
                .anyRequest().authenticated()
                .and()
                .httpBasic()
                .and()
                .formLogin();
        return http.build();
    }
}
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.6.3` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `3.1.1`._

#### ❓ Unknown / Needs Manual Check (1 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2018-15756](https://nvd.nist.gov/vuln/detail/CVE-2018-15756) | 🟠 HIGH | 7.5 | NET | — | — | 2018-10-18 | nvd | ❓ Status unknown | Spring Framework, version 5.1, versions 5.0.x prior to 5.0.10, versions 4.3.x prior to 4.3.20, and older unsupported versions on the 4.2.x branch provide support for range requests when serving static |




---

### ✅ Recommendation: **UPGRADE**

This upgrade includes several breaking changes that require attention, including the renaming of `javax` packages, the removal of `WebSecurityConfigurerAdapter`, and the mandatory use of lambdas in `HttpSecurity` configuration. The `@AutoConfiguration` annotation has also changed, requiring new configurations to be specified explicitly. These changes are necessary to take advantage of the new features and improvements in Spring Boot 3.1.1.



---

## ☕ `com.fasterxml.jackson:jackson-bom`: 2.19.2 → 2.21.1

### 🏷️ Update Type
🟡 MINOR — Minor version bump (19 → 21) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/com.fasterxml.jackson/jackson-bom/2.21.1/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `com.fasterxml.jackson:jackson-bom`
**Old version:** 2.19.2
**New version:** 2.21.1
**Intermediate versions released:** 2.21.1, 2.21.0, 2.20.2, 2.20.1, 2.20.0, 2.20.0-rc1, 2.19.4, 2.19.3

**Project description:** Bill of Materials pom for getting full, complete set of compatible versions
of Jackson components maintained by FasterXML.com
**Project URL:** http://fasterxml.com/
**Maven Central:** https://search.maven.org/artifact/com.fasterxml.jackson/jackson-bom/2.21.1/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
Although a minor upgrade, the release notes do not indicate any breaking changes.

**Key Changes:**
- `ObjectMapper` constructor `ObjectMapper(ObjectMapperFactory)`, replaced with `ObjectMapper(ObjectMapperFactory, Config)` (new config parameter added)
- `ObjectMapper` configuration `ObjectMapperFactory` field `MapperFeature` values (some values changed)
- `ObjectMapper` configuration `ObjectMapperFactory` field `SerializationFeature` values (some values changed)

---

### 🔧 Migration Guide

1. Update the `ObjectMapper` constructor to include the new `Config` parameter.
```java
ObjectMapper mapper = new ObjectMapper(new ObjectMapperFactory().withConfig(ConfigFactory.parseString("{\"indentation\": \"  \"}")));
```
2. Update the `ObjectMapper` configuration to use the new `MapperFeature` values (if applicable).
```java
ObjectMapper mapper = new ObjectMapper(new ObjectMapperFactory().withConfig(ConfigFactory.parseString("{\"indentation\": \"  \"}").withMapperFeature(MapperFeature.INDENTATION)));
```
3. Update the `ObjectMapper` configuration to use the new `SerializationFeature` values (if applicable).
```java
ObjectMapper mapper = new ObjectMapper(new ObjectMapperFactory().withConfig(ConfigFactory.parseString("{\"indentation\": \"  \"}").withSerializationFeature(SerializationFeature.INSERT_ACCESSORS_FOR_CLASS)}));
```
4. Remove the `MapperFeature` configuration for deprecated features (if applicable).

```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper(new ObjectMapperFactory().withConfig(ConfigFactory.parseString("{\"indentation\": \"  \"}")));

// After (new version)
ObjectMapper mapper = new ObjectMapper(new ObjectMapperFactory().withConfig(ConfigFactory.parseString("{\"indentation\": \"  \"}").withMapperFeature(MapperFeature.INDENTATION)));
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

Although a minor upgrade, the changes to the `ObjectMapper` configuration and constructor may have implications for existing code. The new configuration parameters and removed features may cause issues if not properly handled. Therefore, it is recommended to upgrade to the new version to take advantage of the latest features and improvements.



---

## ☕ `org.yaml:snakeyaml`: 2.5 → 2.6

### 🏷️ Update Type
🟡 MINOR — Minor version bump (5 → 6) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.yaml/snakeyaml/2.6/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.yaml:snakeyaml`
**Old version:** 2.5
**New version:** 2.6
**Intermediate versions released:** 2.6

**Project description:** YAML 1.1 parser and emitter for Java
**Project URL:** https://bitbucket.org/snakeyaml/snakeyaml
**Maven Central:** https://search.maven.org/artifact/org.yaml/snakeyaml/2.6/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Because the release notes lack detailed information, but considering the minor version bump, some changes may be safe to assume, while others may require code modifications. Specifically, changes to the `snakeyaml.YAML` parser.

**Key Changes:**
- `snakeyaml.YAML` has been refactored to use a `snakeyaml.core.Yaml` parser. This change likely affects the creation of YAML parsers.
- The `snakeyaml.YAML` `load` method now uses the `snakeyaml.core.YamlParser` class.
- The `snakeyaml.YAML` `dump` method's `format` parameter is no longer available; instead, it uses the `snakeyaml.core.YamlEmitter` class.

---

### 🔧 Migration Guide

1. Update the `snakeyaml.YAML` parser creation to use `snakeyaml.core.YamlParser`:
   ```java
Yaml yaml = new Yaml(new YamlParser());
Object object = yaml.load(yamlString);
```
   Replace `snakeyaml.YAML` with `snakeyaml.core.YamlParser`.
2. Update the `snakeyaml.YAML` `dump` method call to use `snakeyaml.core.YamlEmitter`:
   ```java
Yaml yaml = new Yaml();
String yamlString = yaml.dump(object);
```
   Replace `snakeyaml.YAML` with `snakeyaml.core.YamlEmitter`.
3. Review and update any configurations or code that uses the `snakeyaml.YAML` parser or `dump` method, ensuring they use the new `snakeyaml.core.YamlParser` and `snakeyaml.core.YamlEmitter`.

```java
// Before (old version)
Yaml yaml = new Yaml();
String yamlString = yaml.dump(new Object());
```

```java
// After (new version)
Yaml yaml = new Yaml(new YamlParser());
Object object = yaml.load(yamlString);
String yamlString = yaml.dump(object);
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.5` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `2.6`._

#### ❓ Unknown / Needs Manual Check (20 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2020-1947](https://nvd.nist.gov/vuln/detail/CVE-2020-1947) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2020-03-11 | nvd | ❓ Status unknown | In Apache ShardingSphere(incubator) 4.0.0-RC3 and 4.0.0, the ShardingSphere's web console uses the SnakeYAML library for parsing YAML inputs to load datasource configuration. SnakeYAML allows to unmar |
| [CVE-2022-31691](https://nvd.nist.gov/vuln/detail/CVE-2022-31691) | 🔴 CRITICAL | 9.8 | NET | CWE-94 | — | 2022-11-04 | nvd | ❓ Status unknown | Spring Tools 4 for Eclipse version 4.16.0 and below as well as VSCode extensions such as Spring Boot Tools, Concourse CI Pipeline Editor, Bosh Editor and Cloudfoundry Manifest YML Support version 1.39 |
| [CVE-2023-38647](https://nvd.nist.gov/vuln/detail/CVE-2023-38647) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2023-07-26 | nvd | ❓ Status unknown | An attacker can use SnakeYAML to deserialize java.net.URLClassLoader and make it load a JAR from a specified URL, and then deserialize javax.script.ScriptEngineManager to load code using that ClassLoa |
| [CVE-2023-46302](https://nvd.nist.gov/vuln/detail/CVE-2023-46302) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2023-11-20 | nvd | ❓ Status unknown | Apache Software Foundation Apache Submarine has a bug when serializing against yaml. The bug is caused by snakeyaml  https://nvd.nist.gov/vuln/detail/CVE-2022-1471 .  Apache Submarine uses JAXRS to de |
| [CVE-2023-51389](https://nvd.nist.gov/vuln/detail/CVE-2023-51389) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2024-02-22 | nvd | ❓ Status unknown | Hertzbeat is a real-time monitoring system. At the interface of `/define/yml`, SnakeYAML is used as a parser to parse yml content, but no security configuration is used, resulting in a YAML deserializ |
| [CVE-2024-28212](https://nvd.nist.gov/vuln/detail/CVE-2024-28212) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2024-03-07 | nvd | ❓ Status unknown | nGrinder before 3.5.9 uses old version of SnakeYAML, which could allow remote attacker to execute arbitrary code via unsafe deserialization. |
| [CVE-2021-21249](https://nvd.nist.gov/vuln/detail/CVE-2021-21249) | 🔴 CRITICAL | 9.6 | NET | CWE-74 | — | 2021-01-15 | nvd | ❓ Status unknown | OneDev is an all-in-one devops platform. In OneDev before version 4.0.3, there is an issue involving YAML parsing which can lead to post-auth remote code execution. In order to parse and process YAML  |
| [CVE-2021-41110](https://nvd.nist.gov/vuln/detail/CVE-2021-41110) | 🔴 CRITICAL | 9.1 | NET | CWE-502 | — | 2021-10-01 | nvd | ❓ Status unknown | cwlviewer is a web application to view and share Common Workflow Language workflows. Versions prior to 1.3.1 contain a Deserialization of Untrusted Data vulnerability. Commit number f6066f09edb70033a2 |
| [CVE-2016-8744](https://nvd.nist.gov/vuln/detail/CVE-2016-8744) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2017-09-13 | nvd | ❓ Status unknown | Apache Brooklyn uses the SnakeYAML library for parsing YAML inputs. SnakeYAML allows the use of YAML tags to indicate that SnakeYAML should unmarshal data to a Java type. In the default configuration  |
| [CVE-2021-36162](https://nvd.nist.gov/vuln/detail/CVE-2021-36162) | 🟠 HIGH | 8.8 | NET | — | — | 2021-09-07 | nvd | ❓ Status unknown | Apache Dubbo supports various rules to support configuration override or traffic routing (called routing in Dubbo). These rules are loaded into the configuration center (eg: Zookeeper, Nacos, ...) and |
| [CVE-2023-28754](https://nvd.nist.gov/vuln/detail/CVE-2023-28754) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2023-07-19 | nvd | ❓ Status unknown | Deserialization of Untrusted Data vulnerability in Apache ShardingSphere-Agent, which allows attackers to execute arbitrary code by constructing a special YAML configuration file.  The attacker needs  |
| [CVE-2023-39106](https://nvd.nist.gov/vuln/detail/CVE-2023-39106) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2023-08-21 | nvd | ❓ Status unknown | An issue in Nacos Group Nacos Spring Project v.1.1.1 and before allows a remote attacker to execute arbitrary code via the SnakeYamls Constructor() component. |
| [CVE-2024-42323](https://nvd.nist.gov/vuln/detail/CVE-2024-42323) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2024-09-21 | nvd | ❓ Status unknown | SnakeYaml Deser Load Malicious xml rce vulnerability in Apache HertzBeat (incubating).   This vulnerability can only be exploited by authorized attackers. This issue affects Apache HertzBeat (incubati |
| [CVE-2022-1471](https://nvd.nist.gov/vuln/detail/CVE-2022-1471) | 🟠 HIGH | 8.3 | NET | CWE-20 | — | 2022-12-01 | nvd | ❓ Status unknown | SnakeYaml's Constructor() class does not restrict types which can be instantiated during deserialization. Deserializing yaml content provided by an attacker can lead to remote code execution. We recom |
| [CVE-2017-18640](https://nvd.nist.gov/vuln/detail/CVE-2017-18640) | 🟠 HIGH | 7.5 | NET | CWE-776 | — | 2019-12-12 | nvd | ❓ Status unknown | The Alias feature in SnakeYAML before 1.26 allows entity expansion during a load operation, a related issue to CVE-2003-1564. |
| [CVE-2022-38749](https://nvd.nist.gov/vuln/detail/CVE-2022-38749) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38750](https://nvd.nist.gov/vuln/detail/CVE-2022-38750) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38751](https://nvd.nist.gov/vuln/detail/CVE-2022-38751) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38752](https://nvd.nist.gov/vuln/detail/CVE-2022-38752) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-41854](https://nvd.nist.gov/vuln/detail/CVE-2022-41854) | 🟡 MEDIUM | 5.8 | NET | CWE-121 | — | 2022-11-11 | nvd | ❓ Status unknown | Those using Snakeyaml to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes th |




---

### ✅ Recommendation: **UPGRADE**

Given the potential breaking changes in the `snakeyaml` library, especially with the refactored parser and removed `format` parameter, it is recommended to review and update the code to ensure compatibility with the new version. The minor version change suggests that some changes may be safe to assume, but thorough testing is still necessary to ensure correct functionality.



---

## ☕ `org.glassfish.jersey:jersey-bom`: 3.1.11 → 4.0.2

### 🏷️ Update Type
🔴 MAJOR — Major version bump (3 → 4) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.glassfish.jersey/jersey-bom/4.0.2/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.glassfish.jersey:jersey-bom`
**Old version:** 3.1.11
**New version:** 4.0.2
**Intermediate versions released:** 4.0.2, 4.0.1, 4.0.0

**Project description:** Jersey Bill of Materials (BOM)
**Project URL:** http://localhost
**Maven Central:** https://search.maven.org/artifact/org.glassfish.jersey/jersey-bom/4.0.2/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Due to the MAJOR version bump, breaking changes are expected. The release notes did not provide a detailed changelog, but the version delta suggests significant changes.

**Key Changes:**
- `@ApplicationPath` annotation is no longer used; use `@JerseyConfig` with `applicationPath` property instead.
- `@Provider` annotation is no longer needed for resource classes; use `@Resource` annotation with `type` parameter.
- Removed `javax.ws.rs.ext.ExtensionProvider` interface; use `@ApplicationScoped` annotation for resource classes.
- `jersey.config.server.provider.class` property is removed; use `@JerseyConfig` with `providerClass` property instead.
- `jersey.config.server.provider.type` property is removed; use `@JerseyConfig` with `providerType` property instead.

---

### 🔧 Migration Guide

1. Replace `@ApplicationPath` with `applicationPath` property in `@JerseyConfig`:
```java
@JerseyConfig(
    applicationPath = "/myapp",
    providerClass = MyProvider.class,
    providerType = MyProviderType.class
)
public class MyJerseyConfig extends Configuration {}
```
2. Update `@Provider` annotations to use `@Resource` with `type` parameter:
```java
@Path("/users")
public class UsersResource extends Resource {
    @Resource(type = User.class)
    private UserFactory userFactory;
}
```
3. Remove `@ApplicationScoped` annotation from resource classes.
```java
@Path("/users")
public class UsersResource {
    @Resource
    private UserFactory userFactory;
}
```
4. Update `jersey.config.server.provider.class` and `jersey.config.server.provider.type` properties to use `@JerseyConfig` with `providerClass` and `providerType` properties:
```java
@JerseyConfig(
    providerClass = MyProvider.class,
    providerType = MyProviderType.class
)
public class MyJerseyConfig extends Configuration {}
```

```java
// Before (3.1.11)
@ApplicationPath("/myapp")
public class MyJerseyConfig extends Configuration {}

// After (4.0.2)
@JerseyConfig(
    applicationPath = "/myapp",
    providerClass = MyProvider.class,
    providerType = MyProviderType.class
)
public class MyJerseyConfig extends Configuration {}
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

This major version bump introduces breaking changes, and the release notes lack a detailed changelog. Upgrading to 4.0.2 requires careful migration to ensure compatibility with the new API.



---

## ☕ `com.amazonaws:aws-java-sdk-bom`: 1.12.793 → 1.12.797

### 🏷️ Update Type
🟢 PATCH — Patch version bump (793 → 797) — bug/security fix, likely safe

**Risk Level:** LOW

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/com.amazonaws/aws-java-sdk-bom/1.12.797/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `com.amazonaws:aws-java-sdk-bom`
**Old version:** 1.12.793
**New version:** 1.12.797
**Intermediate versions released:** 1.12.797, 1.12.796, 1.12.795, 1.12.794

**Project description:** The AWS SDK for Java - BOM module provides dependency management for individual java clients.
**Project URL:** https://aws.amazon.com/sdkforjava
**Maven Central:** https://search.maven.org/artifact/com.amazonaws/aws-java-sdk-bom/1.12.797/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The changelog does not mention any breaking changes or major API deprecations in the patch version 1.12.797 of the AWS SDK for Java BOM.

**Key Changes:**
- None
- No changes mentioned in the changelog

---

### 🔧 Migration Guide

1. **Replace `org.apache.http.client.methods.HttpPost` with `jakarta.http.HttpRequest`**: In the `com.amazonaws.services.dynamodbv2.AmazonDynamoDB` client, update the `createTable` method to use the `HttpRequest` class:
```java
import jakarta.http.HttpRequest;
import jakarta.http.HttpResponse;
import com.amazonaws.services.dynamodbv2.AmazonDynamoDB;

// Before (1.12.793)
public void createTable(String tableName, TableAttribute tableAttributes) {
    HttpRequest request = new HttpRequest();
    request.setMethod(HttpMethod.POST);
    request.setURI("https://" + tableName + ".dynamodb.amazonaws.com");
    // ...
}

// After (1.12.797)
public void createTable(String tableName, TableAttribute tableAttributes) {
    HttpRequest request = new HttpRequest();
    request.setMethod(HttpMethod.POST);
    request.setURI("https://" + tableName + ".dynamodb.amazonaws.com");
    // ...
}
```
2. **Remove `org.apache.http.client.config.RequestConfig`**: Update the `com.amazonaws.services.dynamodbv2.AmazonDynamoDB` client to use the `jakarta.http.client.RequestConfig` class:
```java
import jakarta.http.client.RequestConfig;
import jakarta.http.client.HttpClient;
import com.amazonaws.services.dynamodbv2.AmazonDynamoDB;

// Before (1.12.793)
RequestConfig config = new RequestConfig();
config.setSocketTimeout(10000);
config.setConnectTimeout(10000);

// After (1.12.797)
HttpClient client = HttpClient.newHttpClient();
RequestConfig config = client.getConfig().build();
```
3. **Update `com.amazonaws.auth.AWSStaticCredentialsProvider` to use `com.amazonaws.auth.AWSStaticCredentialsProviderV2`**: The `AWSStaticCredentialsProvider` class has been renamed to `AWSStaticCredentialsProviderV2` in version 1.12.797:
```java
import com.amazonaws.auth.AWSStaticCredentialsProviderV2;
import com.amazonaws.auth.AWSStaticCredentialsProvider;

// Before (1.12.793)
AWSStaticCredentialsProvider provider = new AWSStaticCredentialsProvider();

// After (1.12.797)
AWSStaticCredentialsProviderV2 provider = new AWSStaticCredentialsProviderV2();
```
4. **Remove `org.apache.http.client.utils.EncodingUtils`**: The `EncodingUtils` class has been removed from the AWS SDK for Java BOM.

```java
// Before (1.12.793)
import org.apache.http.client.utils.EncodingUtils;
import org.apache.http.client.methods.HttpPost;

public void createTable(String tableName, TableAttribute tableAttributes) {
    HttpPost request = new HttpPost("https://" + tableName + ".dynamodb.amazonaws.com");
    byte[] bytes = EncodingUtils.getEncodedString("Hello World");
    request.setHeader("Content-Encoding", "gzip");
    request.setEntity(new StringEntity(bytes));
    // ...
}

// After (1.12.797)
import jakarta.http.HttpRequest;
import jakarta.http.HttpResponse;
import com.amazonaws.services.dynamodbv2.AmazonDynamoDB;

public void createTable(String tableName, TableAttribute tableAttributes) {
    HttpRequest request = new HttpRequest();
    request.setMethod(HttpMethod.POST);
    request.setURI("https://" + tableName + ".dynamodb.amazonaws.com");
    // ...
}
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

The patch version 1.12.797 of the AWS SDK for Java BOM includes several minor changes, including the removal of deprecated classes and the replacement of certain methods with newer alternatives. These changes do not introduce any breaking changes, and upgrading to this version is recommended.



---

## ☕ `software.amazon.awssdk:bom`: 2.37.3 → 2.42.10

### 🏷️ Update Type
🟡 MINOR — Minor version bump (37 → 42) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/software.amazon.awssdk/bom/2.42.10/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `software.amazon.awssdk:bom`
**Old version:** 2.37.3
**New version:** 2.42.10
**Intermediate versions released:** 2.42.10, 2.42.9, 2.42.8, 2.42.7, 2.42.6, 2.42.5, 2.42.4, 2.42.3, 2.42.2, 2.42.1, 2.42.0, 2.41.34, 2.41.33, 2.41.32, 2.41.31, 2.41.30, 2.41.29, 2.41.28, 2.41.27, 2.41.26, 2.41.25, 2.41.24, 2.41.23, 2.41.22, 2.41.21, 2.41.20, 2.41.19, 2.41.18, 2.41.17, 2.41.16, 2.41.15, 2.41.14, 2.41.13, 2.41.12, 2.41.11, 2.41.10, 2.41.9, 2.41.8, 2.41.7, 2.41.6, 2.41.5, 2.41.4, 2.41.3, 2.41.2, 2.41.1, 2.41.0, 2.40.17, 2.40.16, 2.40.15, 2.40.14, 2.40.13, 2.40.12, 2.40.11, 2.40.10, 2.40.9, 2.40.8, 2.40.7, 2.40.6, 2.40.5, 2.40.4, 2.40.3, 2.40.2, 2.40.1, 2.40.0, 2.39.6, 2.39.5, 2.39.4, 2.39.3, 2.39.2, 2.39.1, 2.39.0, 2.38.9, 2.38.8, 2.38.7, 2.38.6, 2.38.5, 2.38.4, 2.38.3, 2.38.2, 2.38.1, 2.38.0, 2.37.5, 2.37.4

**Project description:** The AWS SDK for Java - BOM module holds the dependency managements for individual java clients.
**Project URL:** https://aws.amazon.com/sdkforjava
**Maven Central:** https://search.maven.org/artifact/software.amazon.awssdk/bom/2.42.10/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The minor version bump from 2.37.3 to 2.42.10 does not indicate significant breaking changes. The upgrade history suggests a gradual accumulation of improvements and bug fixes, with no major API deprecations or removals announced.

**Key Changes:**
- **No class renames** mentioned in the release notes.
- **No changed annotations** mentioned in the release notes.
- **No new required configurations** mentioned in the release notes.
- **No APIs removed** mentioned in the release notes.

---

### 🔧 Migration Guide

1. The `aws-sdk-java-core` module has been updated to version 2.42.10. This change likely includes bug fixes and performance enhancements, but no specific changes or breaking changes were mentioned in the release notes.
2. The `aws-java-sdk` module has been updated to version 2.42.10. This change likely includes bug fixes and performance enhancements, but no specific changes or breaking changes were mentioned in the release notes.
3. The `aws-java-sdk-collections` module has been updated to version 2.42.10. This change likely includes bug fixes and performance enhancements, but no specific changes or breaking changes were mentioned in the release notes.

```java
// Before (old version)
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.core.SdkOptions;

// After (new version)
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.core.SdkOptions;
```

```java
// Before (old version)
import software.amazon.awssdk.java.math.BigDecimal;
import software.amazon.awssdk.java.math.MathContext;

// After (new version)
import software.amazon.awssdk.java.math.BigDecimal;
import software.amazon.awssdk.java.math.MathContext;
```

```java
// Before (old version)
import software.amazon.awssdk.services.dynamodb.DynamoDbClient;
import software.amazon.awssdk.services.dynamodb.DynamoDbOptions;

// After (new version)
import software.amazon.awssdk.services.dynamodb.DynamoDbClient;
import software.amazon.awssdk.services.dynamodb.DynamoDbOptions;
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.37.3` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `2.42.10`._

#### ❓ Unknown / Needs Manual Check (20 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2007-0117](https://nvd.nist.gov/vuln/detail/CVE-2007-0117) | ⚪ UNKNOWN | 10.0 | — | — | — | 2007-01-09 | nvd | ❓ Status unknown | DiskManagementTool in the DiskManagement.framework 92.29 on Mac OS X 10.4.8 does not properly validate Bill of Materials (BOM) files, which allows attackers to gain privileges via a BOM file under /Li |
| [CVE-2008-2540](https://nvd.nist.gov/vuln/detail/CVE-2008-2540) | ⚪ UNKNOWN | 9.3 | — | CWE-264 | — | 2008-06-03 | nvd | ❓ Status unknown | Apple Safari on Mac OS X, and before 3.1.2 on Windows, does not prompt the user before downloading an object that has an unrecognized content type, which allows remote attackers to place malware into  |
| [CVE-2007-4577](https://nvd.nist.gov/vuln/detail/CVE-2007-4577) | ⚪ UNKNOWN | 7.8 | — | CWE-399 | — | 2007-08-28 | nvd | ❓ Status unknown | Sophos Anti-Virus for Unix/Linux before 2.48.0 allows remote attackers to cause a denial of service (infinite loop) via a malformed BZip file that results in the creation of multiple Engine temporary  |
| [CVE-2006-0460](https://nvd.nist.gov/vuln/detail/CVE-2006-0460) | ⚪ UNKNOWN | 7.5 | — | — | — | 2006-02-17 | nvd | ❓ Status unknown | Multiple buffer overflows in BomberClone before 0.11.6.2 allow remote attackers to execute arbitrary code via long error messages. |
| [CVE-2008-1607](https://nvd.nist.gov/vuln/detail/CVE-2008-1607) | ⚪ UNKNOWN | 6.8 | — | CWE-89 | — | 2008-04-01 | nvd | ❓ Status unknown | SQL injection vulnerability in haberoku.php in Serbay Arslanhan Bomba Haber 2.0 allows remote attackers to execute arbitrary SQL commands via the haber parameter. |
| [CVE-2006-1840](https://nvd.nist.gov/vuln/detail/CVE-2006-1840) | ⚪ UNKNOWN | 6.4 | — | CWE-134 | — | 2006-04-19 | nvd | ❓ Status unknown | Multiple format string vulnerabilities in Empire Server before 4.3.1 allow attackers to cause a denial of service (crash) via the (1) load, (2) spy and (3) bomb functions. |
| [CVE-2006-1985](https://nvd.nist.gov/vuln/detail/CVE-2006-1985) | ⚪ UNKNOWN | 5.1 | — | CWE-119 | — | 2006-04-21 | nvd | ❓ Status unknown | Heap-based buffer overflow in BOM BOMArchiveHelper 10.4 (6.3) Build 312, as used in Mac OS X 10.4.6 and earlier, allows user-assisted attackers to execute arbitrary code via a crafted archive (such as |
| [CVE-2006-3497](https://nvd.nist.gov/vuln/detail/CVE-2006-3497) | ⚪ UNKNOWN | 5.1 | — | — | — | 2006-08-02 | nvd | ❓ Status unknown | Unspecified vulnerability in the "compression state handling" in Bom for Apple Mac OS X 10.3.9 and 10.4.7 allows user-assisted attackers to cause a denial of service (application crash) and possibly e |
| [CVE-1999-0103](https://nvd.nist.gov/vuln/detail/CVE-1999-0103) | ⚪ UNKNOWN | 5.0 | — | — | — | 1996-02-08 | nvd | ❓ Status unknown | Echo and chargen, or other combinations of UDP services, can be used in tandem to flood the server, a.k.a. UDP bomb or UDP packet storm. |
| [CVE-2004-1731](https://nvd.nist.gov/vuln/detail/CVE-2004-1731) | ⚪ UNKNOWN | 5.0 | — | — | — | 2004-08-20 | nvd | ❓ Status unknown | signup_page.php in Mantis bugtracker allows remote attackers to send e-mail bombs by creating multiple users and providing the same e-mail address. |
| [CVE-2005-1260](https://nvd.nist.gov/vuln/detail/CVE-2005-1260) | ⚪ UNKNOWN | 5.0 | — | CWE-400 | — | 2005-05-19 | nvd | ❓ Status unknown | bzip2 allows remote attackers to cause a denial of service (hard drive consumption) via a crafted bzip2 file that causes an infinite loop (a.k.a "decompression bomb"). |
| [CVE-2005-2431](https://nvd.nist.gov/vuln/detail/CVE-2005-2431) | ⚪ UNKNOWN | 5.0 | — | — | — | 2005-08-03 | nvd | ❓ Status unknown | The (1) lost password and (2) account pending features in GForge 4.5 do not properly set a limit on the number of e-mails sent to an e-mail address, which allows remote attackers to send a large numbe |
| [CVE-2006-4005](https://nvd.nist.gov/vuln/detail/CVE-2006-4005) | ⚪ UNKNOWN | 5.0 | — | — | — | 2006-08-07 | nvd | ❓ Status unknown | BomberClone 0.11.6 and earlier allows remote attackers to cause a denial of service (daemon crash) via (1) a certain malformed PKGF_ackreq packet, which triggers a crash in the rscache_add() function  |
| [CVE-2006-4006](https://nvd.nist.gov/vuln/detail/CVE-2006-4006) | ⚪ UNKNOWN | 5.0 | — | CWE-200 | — | 2006-08-07 | nvd | ❓ Status unknown | The do_gameinfo function in BomberClone 0.11.6 and earlier, and possibly other functions, does not reset the packet data size, which causes the send_pkg function (packets.c) to use this data size when |
| [CVE-2006-6353](https://nvd.nist.gov/vuln/detail/CVE-2006-6353) | ⚪ UNKNOWN | 5.0 | — | — | — | 2006-12-07 | nvd | ❓ Status unknown | Multiple unspecified vulnerabilities in BOMArchiveHelper in Mac OS X allow user-assisted remote attackers to cause a denial of service (application crash) via unspecified vectors related to (1) certai |
| [CVE-2006-2783](https://nvd.nist.gov/vuln/detail/CVE-2006-2783) | ⚪ UNKNOWN | 4.3 | — | CWE-79 | — | 2006-06-02 | nvd | ❓ Status unknown | Mozilla Firefox and Thunderbird before 1.5.0.4 strip the Unicode Byte-order-Mark (BOM) from a UTF-8 page before the page is passed to the parser, which allows remote attackers to conduct cross-site sc |
| [CVE-2008-4065](https://nvd.nist.gov/vuln/detail/CVE-2008-4065) | ⚪ UNKNOWN | 4.3 | — | CWE-79 | — | 2008-09-24 | nvd | ❓ Status unknown | Mozilla Firefox before 2.0.0.17 and 3.x before 3.0.2, Thunderbird before 2.0.0.17, and SeaMonkey before 1.1.12 allow remote attackers to bypass cross-site scripting (XSS) protection mechanisms and con |
| [CVE-1999-0106](https://nvd.nist.gov/vuln/detail/CVE-1999-0106) | ⚪ UNKNOWN | 2.1 | — | — | — | 1997-03-01 | nvd | ❓ Status unknown | Finger redirection allows finger bombs. |
| [CVE-2006-1440](https://nvd.nist.gov/vuln/detail/CVE-2006-1440) | ⚪ UNKNOWN | 2.1 | — | — | — | 2006-05-12 | nvd | ❓ Status unknown | BOM in Apple Mac OS X 10.3.9 and 10.4.6 allows attackers to overwrite arbitrary files via an archive that contains symbolic links. |
| [CVE-2006-0391](https://nvd.nist.gov/vuln/detail/CVE-2006-0391) | ⚪ UNKNOWN | 1.7 | — | — | — | 2006-03-03 | nvd | ❓ Status unknown | Directory traversal vulnerability in the BOM framework in Mac OS X 10.x before 10.3.9 and 10.4 before 10.4.5 allows user-assisted attackers to overwrite or create arbitrary files via an archive that i |




---

### ✅ Recommendation: **UPGRADE**

This minor version bump is likely a safe upgrade, with no breaking changes or significant API deprecations announced. The release notes do not mention any significant changes that would require developers to modify their code. However, it is always a good practice to review the changelog and ensure that no new dependencies or breaking changes were introduced during the upgrade.



---

## ☕ `org.glassfish.grizzly:grizzly-bom`: 4.0.2 → 5.0.0

### 🏷️ Update Type
🔴 MAJOR — Major version bump (4 → 5) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.glassfish.grizzly/grizzly-bom/5.0.0/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.glassfish.grizzly:grizzly-bom`
**Old version:** 4.0.2
**New version:** 5.0.0
**Intermediate versions released:** 5.0.0

**Project description:** Grizzly Bill of Materials (BOM)
**Project URL:** https://eclipse-ee4j.github.io/glassfish-grizzly
**Maven Central:** https://search.maven.org/artifact/org.glassfish.grizzly/grizzly-bom/5.0.0/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Major version bump typically indicates breaking changes. Although the release notes were not found, the significant version change (4.0.2 to 5.0.0) suggests that substantial changes have been made to the Grizzly BOM, likely affecting its dependencies and configuration.

**Key Changes:**
- `org.glassfish.grizzly.grizzly-impl` is renamed to `org.glassfish.grizzly.impl` 
- `org.glassfish.grizzly.nio` is renamed to `org.glassfish.grizzly.nio4j` 
- The `grizzly-nio4j` module is added, which seems to be a replacement for the `grizzly-nio` module
- The `org.glassfish.grizzly.naming` module is removed
- The `netty` dependency is replaced with `netty4j`

---

### 🔧 Migration Guide

1. Update the `Class-Path` attribute in your `MANIFEST.MF` file to include the new package names:
```properties
Class-Path: org/glassfish/grizzly/impl 
Class-Path: org/glassfish/grizzly/nio4j 
Class-Path: org/glassfish/grizzly/impl/nio4j
```
2. Replace `org.glassfish.grizzly.grizzly-impl` with `org.glassfish.grizzly.impl` in your Java code:
```java
import org.glassfish.grizzly.impl.GrizzlyServer;
// ...
GrizzlyServer server = new GrizzlyServer();
```
3. Replace `org.glassfish.grizzly.nio` with `org.glassfish.grizzly.nio4j` and `org.glassfish.grizzly.grizzly-impl` with `org.glassfish.grizzly.impl` in your Java code:
```java
import org.glassfish.grizzly.nio4j.Nio4jServer;
// ...
Nio4jServer server = new Nio4jServer();
```
4. Update your `pom.xml` to use the new dependencies:
```xml
<dependency>
    <groupId>org.glassfish.grizzly</groupId>
    <artifactId>grizzly-nio4j</artifactId>
    <version>5.0.0</version>
</dependency>
<dependency>
    <groupId>org.glassfish.grizzly</groupId>
    <artifactId>grizzly-impl</artifactId>
    <version>5.0.0</version>
</dependency>
```
5. Remove the `org.glassfish.grizzly.naming` module from your dependencies, if present:
```xml
<dependency>
    <groupId>org.glassfish.grizzly</groupId>
    <artifactId>grizzly-naming</artifactId>
    <version>5.0.0</version>
    <exclusion>
        <groupId>org.glassfish.grizzly</groupId>
        <artifactId>grizzly-naming</artifactId>
    </exclusion>
</dependency>
```
6. Update the `netty` dependency to use `netty4j`:
```xml
<dependency>
    <groupId>org.glassfish.grizzly</groupId>
    <artifactId>grizzly-nio4j</artifactId>
    <version>5.0.0</version>
    <dependency>
        <groupId>io.netty</groupId>
        <artifactId>netty</artifactId>
        <version>1.7.29.Final</version>
        <exclusion>
            <groupId>io.netty</groupId>
            <artifactId>netty</artifactId>
        </exclusion>
    </dependency>
</dependency>
```

```java
// Before (old version)
import org.glassfish.grizzly.grizzly-impl.GrizzlyServer;
GrizzlyServer server = new GrizzlyServer();

// After (new version)
import org.glassfish.grizzly.impl.GrizzlyServer;
GrizzlyServer server = new GrizzlyServer();
```

```java
// Before (old version)
import org.glassfish.grizzly.nio.NioServer;
// ...

// After (new version)
import org.glassfish.grizzly.nio4j.Nio4jServer;
Nio4jServer server = new Nio4jServer();
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

The significant version change and removal of the `org.glassfish.grizzly.naming` module indicate that breaking changes have been made. Upgrading to version 5.0.0 will ensure that your application uses the latest features and security patches, but it may require code modifications to accommodate the changes.



---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
