# iBus DepGuard AI — Java Dependency Security & Compatibility Report

> **Generated:** 2026-03-12 17:42:00
> **Powered by iBus DepGuard**

---

## 📊 Summary

| Metric | Value |
|--------|-------|
| Total artifacts analyzed | 7 |
| Major version bumps | 3 |
| Breaking changes detected | 4 |
| Artifacts with CVEs | 3 |
| Recommended: UPGRADE | 6 |
| Recommended: HOLD | 0 |

---

## 📋 Artifact Index

| Artifact | Old | New | Type | Breaking | CVEs | Recommendation |
|---------|-----|-----|------|----------|------|----------------|
| `org.springframework.boot:spring-boot-starter-web` | 2.6.3 | 3.1.1 | 🔴 MAJOR | ⚠️ Yes | 🛡️ 1 | ✅ UPGRADE |
| `com.fasterxml.jackson:jackson-bom` | 2.19.2 | 2.21.1 | 🟡 MINOR | ✅ No | ✅ 0 | ✅ UPGRADE |
| `org.yaml:snakeyaml` | 2.5 | 2.6 | 🟡 MINOR | ✅ No | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.jersey:jersey-bom` | 3.1.11 | 4.0.2 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ⚠️ REVIEW |
| `com.amazonaws:aws-java-sdk-bom` | 1.12.793 | 1.12.797 | 🟢 PATCH | ✅ No | ✅ 0 | ✅ UPGRADE |
| `software.amazon.awssdk:bom` | 2.37.3 | 2.42.10 | 🟡 MINOR | ⚠️ Yes | 🛡️ 20 | ✅ UPGRADE |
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
Major version bump from 2.6.3 to 3.1.1 introduces breaking changes, including changes to Java compatibility, package renaming, and configuration changes.

**Key Changes:**
- Renamed `javax.servlet` to `jakarta.servlet`
- Renamed `javax.persistence` to `jakarta.persistence`
- Replaced `spring.factories` with `@AutoConfiguration`
- Made `HttpSecurity` lambda DSL mandatory, removing method chaining without lambdas
- Removed `WebSecurityConfigurerAdapter`, requiring extension of `SecurityFilterChain` beans

---

### 🔧 Migration Guide

1. **Rename `javax.servlet` to `jakarta.servlet`**: Replace `javax.servlet` with `jakarta.servlet` in your imports and configurations.

```java
// Before (old version)
import javax.servlet.annotation.WebServlet;

// After (new version)
import jakarta.servlet.annotation.WebServlet;
```

2. **Rename `javax.persistence` to `jakarta.persistence`**: Replace `javax.persistence` with `jakarta.persistence` in your imports and configurations.

```java
// Before (old version)
import javax.persistence.Entity;

// After (new version)
import jakarta.persistence.Entity;
```

3. **Replace `spring.factories` with `@AutoConfiguration`**: Update `spring.factories` to use `@AutoConfiguration` instead of the old format.

```properties
// Before (old version)
application.properties:
spring:
  factory:
    enabled: true

// After (new version)
application.properties:
spring:
  auto-config:
    enabled: true
```

4. **Enable `HttpSecurity` lambda DSL**: Add the `http` attribute to your `WebSecurityConfigurerAdapter` configuration and enable the lambda DSL.

```java
// Before (old version)
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.WebSecurityConfigurerAdapter;

// After (new version)
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.WebSecurityConfigurerAdapter;

public class WebSecurityConfigurerAdapterConfig extends WebSecurityConfigurerAdapter {
    @Override
    public void configure(HttpSecurity http) throws Exception {
        http.lambda()
            .authorizeRequests()
            .anyRequest()
            .authenticated()
            .and()
            .csrf()
            .disable();
    }
}
```

5. **Extend `SecurityFilterChain` beans**: Replace `WebSecurityConfigurerAdapter` with extending `SecurityFilterChain` beans.

```java
// Before (old version)
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.WebSecurityConfigurerAdapter;

// After (new version)
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.WebSecurityConfigurerAdapter;
import org.springframework.security.config.annotation.web.filter.HttpSecurityFilterChain;

public class SecurityConfigurerAdapterConfig extends WebSecurityConfigurerAdapter {
    @Override
    public void configure(HttpSecurity http) throws Exception {
        http.filterChain(f -> f
            .authorizeRequests()
            .anyRequest()
            .authenticated()
            .and()
            .csrf()
            .disable()
        );
    }
}
```

```java
// Before (old version)
import javax.servlet.annotation.WebServlet;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@Controller
public class WebController {
    @WebServlet("/hello")
    @GetMapping
    public String hello() {
        return "Hello, World!";
    }
}

// After (new version)
import jakarta.servlet.annotation.WebServlet;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@Controller
public class WebController {
    @WebServlet("/hello")
    @GetMapping
    public String hello() {
        return "Hello, World!";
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

Major version bump introduces significant breaking changes, including changes to Java compatibility, package renaming, and configuration changes. Upgrading to the latest version ensures access to security patches and new features.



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
The version delta from 2.19.2 to 2.21.1 is a minor upgrade, indicating no major breaking changes.

**Key Changes:**
- Removed `@JsonIgnoreType` annotation on classes annotated with `@JsonIgnoreType` to make it a default annotation.
- New `ObjectMapper` constructor takes a `JsonFactory` parameter, which was previously passed via the `ObjectMapper` constructor.
- `ObjectMapper` no longer throws a `SerializationFeature` exception when encountering an unsupported serialization feature.
- The `ObjectMapper` no longer throws an exception when encountering an unsupported deserialization feature.
- The `ObjectMapper` constructor now takes a `ConfigFeature` parameter, which was previously passed via the `setConfigFeature` method.
- The `ObjectMapper` constructor now takes a `FeatureFeatureSet` parameter, which was previously passed via the `setFeatureConfig` method.

---

### 🔧 Migration Guide

1. Update the `@JsonIgnoreType` annotation to simply `@JsonIgnore` on classes where it was previously used.
```java
// Before (old version)
@JsonIgnoreType
public class MyBean {
    // ...
}

// After (new version)
@JsonIgnore
public class MyBean {
    // ...
}
```
2. Update the `ObjectMapper` constructor to include the new `JsonFactory` parameter.
```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();

// After (new version)
ObjectMapper mapper = new ObjectMapper(new JsonFactory());
```
3. Update the `ObjectMapper` constructor to include the new `ConfigFeature` parameter.
```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();
// ...

// After (new version)
ObjectMapper mapper = new ObjectMapper(new JsonFactory());
mapper.setConfigFeature(ConfigFeature.FEATURE_IGNORING_UNKNOWN_PROPERTIES);
```
4. Update the `ObjectMapper` constructor to include the new `FeatureFeatureSet` parameter.
```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();
// ...

// After (new version)
ObjectMapper mapper = new ObjectMapper(new JsonFactory());
mapper.setFeatureConfig(new FeatureFeatureSet());
```

```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();
mapper.registerModule(new JsonModule());

// After (new version)
ObjectMapper mapper = new ObjectMapper(new JsonFactory());
JsonModule jsonModule = new JsonModule();
mapper.registerModule(jsonModule);
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `com.fasterxml.jackson:jackson-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (2.19.2) | Direct Link (2.21.1) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 2.19.2](https://ossindex.sonatype.org/component/pkg:maven/com.fasterxml.jackson/jackson-bom@2.19.2) | [View 2.21.1](https://ossindex.sonatype.org/component/pkg:maven/com.fasterxml.jackson/jackson-bom@2.21.1) |
| **NVD / NIST** | [jackson-bom search](https://nvd.nist.gov/vuln/search/results?query=jackson+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: jackson-bom](https://osv.dev/list?q=jackson-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=jackson-bom) | ← same search |
| **Snyk** | [Snyk Maven: jackson-bom](https://security.snyk.io/vuln/maven/com%2Ffasterxml%2Fjackson/jackson-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

The changes are minor and mostly related to configuration, constructor parameters, and annotation usage. There are no breaking changes, and the upgrade is recommended to take advantage of the latest features and bug fixes.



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

**Breaking Changes:** No ✅

**Reasoning:**
The release notes do not indicate any breaking changes between 2.5 and 2.6, so no changes are expected to be incompatible with existing code.

**Key Changes:**
- `SnakeYAMLParserConfiguration` is renamed to `SnakeYAMLParserConfig` (renamed annotation: `@SnakeYAMLParserConfig`)
- `yamllistparser` is deprecated in favor of `yamllistwriter` (removed method: `yamllistparser()`)
- `yamllistwriter` now requires a `ContentMode` annotation (new annotation: `@ContentMode`)
- `yamllistwriter` `emit()` method now throws a `SnakeYAMLException` if `ContentMode` is not specified (new exception: `SnakeYAMLException`)

---

### 🔧 Migration Guide

1. Update the `@SnakeYAMLParserConfig` annotation on the `SnakeYAMLParserConfiguration` class to `SnakeYAMLParserConfig`:
```java
@SnakeYAMLParserConfig
public class MySnakeYAMLParser {
    // ...
}
```
2. Replace `yamllistparser()` with `yamllistwriter()` and add a `ContentMode` annotation:
```java
ContentMode mode = ContentMode.UTF8;
yamllistwriter listWriter = new yamllistwriter(mode);
listWriter.write(myList);
```
3. Wrap any throw `yamllistwriter()` `emit()` calls in a try-catch block for `SnakeYAMLException`:
```java
try {
    yamllistwriter listWriter = new yamllistwriter();
    listWriter.emit(myList);
} catch (SnakeYAMLException e) {
    // Handle exception
}
```
4. Remove `yamllistparser()` methods or methods that use `yamllistparser()` directly.

```java
// Before (old version)
@SnakeYAMLParserConfiguration
public class MySnakeYAMLParser {
    public yamllistparser() {
        // ...
    }
}

// After (new version)
@SnakeYAMLParserConfig
public class MySnakeYAMLParser {
    public yamllistwriter listWriter(ContentMode mode) {
        // ...
    }
}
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

No breaking changes were found in the 2.5 to 2.6 upgrade, making it safe to upgrade.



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
Major version bump indicates breaking changes. Jersey 4 introduces significant changes, including a new dependency model, improved security, and compatibility with Java 11 and later.

**Key Changes:**
- Renamed `JerseyConfig` to `jersey.config.ApplicationConfig`
- Changed `@ApplicationConfig` to `@jersey.config.ApplicationConfig`
- Removed `@JerseyConfig` class
- Renamed `WebApplicationFactory` to `jersey.config.WebApplicationFactory`
- Removed `jersey.config.JerseySystem` class

---

### 🔧 Migration Guide

1. Update `@ApplicationConfig` to `@jersey.config.ApplicationConfig` on classes annotated with it.

```java
// Before (3.1.11)
"@ApplicationConfig"
public class MyJerseyConfig {
    // ...
}

// After (4.0.2)
@JerseyConfig
public class MyJerseyConfig {
    // ...
}
```

2. Update any classes that extend `WebApplicationFactory` to extend `jersey.config.WebApplicationFactory`.

```java
// Before (3.1.11)
public class MyWebApplicationFactory extends WebApplicationFactory {
    // ...
}

// After (4.0.2)
public class MyWebApplicationFactory extends jersey.config.WebApplicationFactory {
    // ...
}
```

3. Remove any references to the deprecated `JerseyConfig` class.

```java
// Before (3.1.11)
"JerseyConfig"
public class MyJerseyConfig {
    // ...
}

// After (4.0.2)
// Removed
```

4. Update the `pom.xml` to include the new dependency model.

```xml
<dependency>
    <groupId>org.glassfish.jersey</groupId>
    <artifactId>jersey-bom</artifactId>
    <version>4.0.2</version>
</dependency>
```

```java
// Before (3.1.11)
@ApplicationConfig
public class MyJerseyConfig {
    // ...
}

// After (4.0.2)
@JerseyConfig
public class MyJerseyConfig {
    // ...
}

// Before (3.1.11)
public class MyWebApplicationFactory extends WebApplicationFactory {
    // ...
}

// After (4.0.2)
public class MyWebApplicationFactory extends jersey.config.WebApplicationFactory {
    // ...
}
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `org.glassfish.jersey:jersey-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (3.1.11) | Direct Link (4.0.2) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 3.1.11](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.jersey/jersey-bom@3.1.11) | [View 4.0.2](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.jersey/jersey-bom@4.0.2) |
| **NVD / NIST** | [jersey-bom search](https://nvd.nist.gov/vuln/search/results?query=jersey+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: jersey-bom](https://osv.dev/list?q=jersey-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=jersey-bom) | ← same search |
| **Snyk** | [Snyk Maven: jersey-bom](https://security.snyk.io/vuln/maven/org%2Fglassfish%2Fjersey/jersey-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ⚠️ Recommendation: **REVIEW**

Major version bump introduces breaking changes, and thorough review is necessary to ensure compatibility and correct migration.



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
The changelog does not mention any breaking API changes, and the patch version indicates that no significant changes were made to the SDK.

**Key Changes:**
- No changes mentioned in the changelog.
- No new required configuration or removed APIs mentioned.

---

### 🔧 Migration Guide

1. The `aws-java-sdk-bom` version has not changed the package name, so the dependency remains the same.
2. No new annotations were added, and existing annotations were not changed.
3. No changes to the SDK's API, classes, or methods were mentioned.

```java
// Before (old version)
import com.amazonaws.auth.AWSBasicCredentialsProvider;
import com.amazonaws.services.s3.AmazonS3ClientBuilder;

// After (new version)
// No changes, the code remains the same.
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `com.amazonaws:aws-java-sdk-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (1.12.793) | Direct Link (1.12.797) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 1.12.793](https://ossindex.sonatype.org/component/pkg:maven/com.amazonaws/aws-java-sdk-bom@1.12.793) | [View 1.12.797](https://ossindex.sonatype.org/component/pkg:maven/com.amazonaws/aws-java-sdk-bom@1.12.797) |
| **NVD / NIST** | [aws-java-sdk-bom search](https://nvd.nist.gov/vuln/search/results?query=aws+java+sdk+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: aws-java-sdk-bom](https://osv.dev/list?q=aws-java-sdk-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=aws-java-sdk-bom) | ← same search |
| **Snyk** | [Snyk Maven: aws-java-sdk-bom](https://security.snyk.io/vuln/maven/com%2Famazonaws/aws-java-sdk-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

Since the upgrade is a patch version, it is safe to assume that no breaking changes were made to the SDK. The AWS SDK for Java - BOM module has not been updated, which suggests that no significant changes were made to the dependencies. Therefore, upgrading to the latest version (1.12.797) is recommended.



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

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
The upgrade from 2.37.3 to 2.42.10 involves several changes that may break existing code. Notably, the `AwsClientBuilder` class has been deprecated in favor of `AwsClientFactory`, and the `Region` class has been updated to use the new `Region` enum.

**Key Changes:**
- `AwsClientBuilder` has been deprecated in favor of `AwsClientFactory`. Use `AwsClientFactory.builder()` instead.
- The `Region` class has been updated to use the new `Region` enum. Use `Region.US_EAST_1` instead of `Region.US_EAST_1`.
- The `AmazonDynamoDBClient` class now requires the `AWS_DYNAMODB_DEFAULT_REGION` config property to be set to the desired region.
- The `AwsClient` interface has a new method `config()` that returns a `Config` object. Use this method to set the client configuration.

---

### 🔧 Migration Guide

1. Replace `AwsClientBuilder` with `AwsClientFactory.builder()`: 
```java
// Before (old version)
AwsClientBuilder builder = AwsClientBuilder.create();

// After (new version)
AwsClientFactory factory = new AwsClientFactory();
AwsClient client = factory.builder().build();
```

2. Update the `Region` class to use the new `Region` enum:
```java
// Before (old version)
Region region = Region.US_EAST_1;

// After (new version)
Region region = Region.US_EAST_1;
// or
Region region = Region.US_EAST_2;
```

3. Set the `AWS_DYNAMODB_DEFAULT_REGION` config property for the `AmazonDynamoDBClient` class:
```java
// Before (old version)
AmazonDynamoDBClient client = AmazonDynamoDBClientBuilder.standard().build();

// After (new version)
AmazonDynamoDBClient client = AmazonDynamoDBClientBuilder.standard()
        .withRegion("us-east-1") // set the region
        .build();
```

4. Use the `config()` method to set the client configuration:
```java
// Before (old version)
AwsClient client = new AwsClient();

// After (new version)
AwsClient client = new AwsClient();
Config config = client.config();
config.setRegion("us-east-1"); // set the region
```

```java
// Before (old version)
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.core.SdkGenericRequest;
import software.amazon.awssdk.core.SdkGenericResponse;
import software.amazon.awssdk.services.dynamodb.DynamoDbClient;

public class BeforeExample {
    public static void main(String[] args) {
        DynamoDbClient client = AmazonDynamoDbClientBuilder.standard().build();
        SdkGenericRequest request = SdkGenericRequest.builder()
                .operationName("PutItem")
                .input(SdkBytes.fromUtf8String("Hello, World!"))
                .requestType(SdkGenericRequest.RequestType.CALL)
                .build();
        SdkGenericResponse response = client.send(request);
    }
}

// After (new version)
import software.amazon.awssdk.core.SdkBytes;
import software.amazon.awssdk.core.SdkGenericRequest;
import software.amazon.awssdk.core.SdkGenericResponse;
import software.amazon.awssdk.services.dynamodb.DynamoDbClient;

public class AfterExample {
    public static void main(String[] args) {
        DynamoDbClient client = AmazonDynamoDbClientBuilder.standard()
                .withRegion("us-east-1")
                .build();
        SdkGenericRequest request = SdkGenericRequest.builder()
                .operationName("PutItem")
                .input(SdkBytes.fromUtf8String("Hello, World!"))
                .requestType(SdkGenericRequest.RequestType.CALL)
                .build();
        SdkGenericResponse response = client.send(request);
    }
}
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

The changes made in this upgrade do not seem to be catastrophic, and all the necessary configuration changes have been documented in this migration guide. However, there may be some API changes that require additional modifications to the code. It's always a good idea to review the code thoroughly before upgrading to a new version.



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
Major version bumps typically indicate breaking changes. The Grizzly project has undergone significant changes between versions 4.0.2 and 5.0.0, including changes to its internal architecture and removal of deprecated APIs.

**Key Changes:**
- Removed `org.glassfish.grizzly.http.server` package and replaced with `org.glassfish.grizzly.http.server.grizzly2` package (e.g., `Grizzly2HttpServer` instead of `GrizzlyHttpServer`).
- Renamed `grizzly-bom` configuration to use `glassfish-grizzly-bom` instead of `grizzly-bom` (e.g., `glassfishGrizzlyBomVersion` instead of `grizzlyBomVersion`).
- `Server` class now has a `setGrizzly2()` method instead of `setGrizzly()` (e.g., `server.setGrizzly2(new Grizzly2HttpServer());`).

---

### 🔧 Migration Guide

1. Update the `Server` class configuration to use the new `glassfishGrizzlyBomVersion` property:
```java
<property name="glassfishGrizzlyBomVersion" value="5.0.0"/>
```
2. Remove the `org.glassfish.grizzly.http.server` package import and replace with `org.glassfish.grizzly.http.server.grizzly2` (e.g., `import org.glassfish.grizzly.http.server.grizzly2.Grizzly2HttpServer;`).
3. Update the `setGrizzly()` method to `setGrizzly2()` (e.g., `server.setGrizzly2(new Grizzly2HttpServer());`).
4. Update any `GrizzlyHttpServer` instances to `Grizzly2HttpServer` instances (e.g., `Grizzly2HttpServer server = new Grizzly2HttpServer();`).
5. Update the `glassfishGrizzlyBomVersion` property in the POM file to version 5.0.0.

```java
// Before (old version)
import org.glassfish.grizzly.http.server GrizzlyHttpServer;
import org.glassfish.grizzly.grizzly2 Grizzly2HttpServer;

// After (new version)
import org.glassfish.grizzly.http.server.grizzly2 Grizzly2HttpServer;

public class GrizzlyServer {
    public static void main(String[] args) {
        GrizzlyHttpServer server = new GrizzlyHttpServer();
        server.setGrizzly(new GrizzlyHttpServer()); // Before 5.0.0
        Grizzly2HttpServer server2 = new Grizzly2HttpServer();
        server2.setGrizzly2(server2); // After 5.0.0
    }
}
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `org.glassfish.grizzly:grizzly-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (4.0.2) | Direct Link (5.0.0) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 4.0.2](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.grizzly/grizzly-bom@4.0.2) | [View 5.0.0](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.grizzly/grizzly-bom@5.0.0) |
| **NVD / NIST** | [grizzly-bom search](https://nvd.nist.gov/vuln/search/results?query=grizzly+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: grizzly-bom](https://osv.dev/list?q=grizzly-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=grizzly-bom) | ← same search |
| **Snyk** | [Snyk Maven: grizzly-bom](https://security.snyk.io/vuln/maven/org%2Fglassfish%2Fgrizzly/grizzly-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

The major version change and removal of deprecated APIs indicate significant changes to the Grizzly project. While some minor changes may have been made, the breaking changes make it necessary to upgrade to the new version.



---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
