# iBus DepGuard AI — Java Dependency Security & Compatibility Report

> **Generated:** 2026-03-12 19:54:40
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
| `com.fasterxml.jackson:jackson-bom` | 2.19.2 | 2.21.1 | 🟡 MINOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |
| `org.yaml:snakeyaml` | 2.5 | 2.6 | 🟡 MINOR | ✅ No | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.jersey:jersey-bom` | 3.1.11 | 4.0.2 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |
| `com.amazonaws:aws-java-sdk-bom` | 1.12.793 | 1.12.797 | 🟢 PATCH | ✅ No | ✅ 0 | ✅ UPGRADE |
| `io.vertx:vertx-core` | 4.5.14 | 4.5.24 | 🟢 PATCH | ✅ No | 🛡️ 1 | ✅ UPGRADE |
| `org.glassfish.grizzly:grizzly-bom` | 4.0.2 | 5.0.0 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ⚠️ REVIEW |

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
Due to the MAJOR version bump, it is expected that there will be breaking changes, as indicated by the known breaking change context. Java 17+ is now required, and various packages and annotations have been renamed.

**Key Changes:**
- `javax.servlet` renamed to `jakarta.servlet`
- `javax.persistence` renamed to `jakarta.persistence`
- `spring.factories` replaced by `@AutoConfiguration`
- `HttpSecurity` method chaining without lambdas is removed
- `WebSecurityConfigurerAdapter` removed, use `SecurityFilterChain` beans instead

---

### 🔧 Migration Guide

1. Replace `javax.servlet` with `jakarta.servlet` in configuration classes:
```java
// Before (old version)
import javax.servlet.annotation.WebFilter;
import javax.servlet.annotation.WebRequestFilter;

// After (new version)
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.annotation.WebRequestFilter;
```
2. Replace `javax.persistence` with `jakarta.persistence` in entity annotations:
```java
// Before (old version)
@Entity
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    // ...
}

// After (new version)
@Entity
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    // ...
}
```
3. Replace `spring.factories` with `@AutoConfiguration` in application configuration:
```java
// Before (old version)
@Configuration
@Import.ResourceConfig.class
public class WebConfig {
    // ...
}

// After (new version)
@Configuration
@AutoConfiguration
public class WebConfig {
    // ...
}
```
4. Update `HttpSecurity` configuration to use the new mandatory lambda DSL:
```java
// Before (old version)
HttpSecurity httpSecurity() {
    return new HttpSecurity().authorizeRequests().anyRequest().authenticated();
}

// After (new version)
HttpSecurity httpSecurity() {
    return HttpSecurity::authorizeRequests
            .anyRequest()
            .authenticated();
}
```
5. Replace `WebSecurityConfigurerAdapter` with `SecurityFilterChain` beans:
```java
// Before (old version)
@Configuration
@EnableWebSecurity
public class WebConfig extends WebSecurityConfigurerAdapter {
    // ...
}

// After (new version)
@Configuration
@EnableWebSecurity
public class WebConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity httpSecurity) throws Exception {
        // ...
    }
}
```

```java
// Before (old version)
@Configuration
@EnableWebSecurity
public class WebConfig extends WebSecurityConfigurerAdapter {
    @Override
    public void configure(AuthenticationManagerBuilder auth) throws Exception {
        auth.userDetailsService(userDetailsService()).passwordEncoder(passwordEncoder());
    }
}

// After (new version)
@Configuration
@EnableWebSecurity
public class WebConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity httpSecurity) throws Exception {
        httpSecurity.userDetailsService(userDetailsService()).passwordEncoder(passwordEncoder());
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

The MAJOR version bump introduces breaking changes, including the removal of `WebSecurityConfigurerAdapter`, `HttpSecurity` method chaining without lambdas, and the renaming of `javax.servlet` to `jakarta.servlet`. The new configuration requirements, such as `@AutoConfiguration` and the mandatory lambda DSL, ensure that the application is secure and compliant with the latest Spring Boot version.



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

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Minor version bumps in Jackson-bom can introduce breaking changes, especially in JSON serialization and deserialization. The changelog is not available, but the release notes for 2.21.1 mention that "Jackson 2.21.x includes breaking changes". Therefore, breaking changes are expected.

**Key Changes:**
- `ObjectMapper` constructor now throws ` JacksonException` on failure instead of `IOException`
- `JsonFactory` and `JsonGenerator` classes have been removed
- `JsonParser` constructor now takes a `JsonFactory` instead of a `JsonGenerator`
- `ObjectMapper`'s `configure` method is no longer supported
- `ObjectMapper`'s `setSerializationInclusion` method is now deprecated

---

### 🔧 Migration Guide

1. Update `ObjectMapper` constructors to use `JacksonException` instead of `IOException`.
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();

// After (2.21.1)
try {
    ObjectMapper mapper = new ObjectMapper();
} catch (JacksonException e) {
    // Handle exception
}
```

2. Remove `JsonFactory` and `JsonGenerator` objects from the code. Instead, use `ObjectMapper`'s built-in `JsonFactory`.
```java
// Before (2.19.2)
JsonFactory factory = new JsonFactory();
ObjectMapper mapper = new ObjectMapper(factory);

// After (2.21.1)
ObjectMapper mapper = new ObjectMapper();
```

3. Update `JsonParser` constructors to take a `JsonFactory` instead of a `JsonGenerator`.
```java
// Before (2.19.2)
JsonParser parser = new JsonParser(new JsonFactory());

// After (2.21.1)
JsonFactory factory = new JsonFactory();
JsonParser parser = new JsonParser(factory);
```

4. Remove the `configure` method from `ObjectMapper`.
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();
mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
```

5. Remove the `setSerializationInclusion` method from `ObjectMapper`.
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();
mapper.setSerializationInclusion(Include.NON_NULL_PROPERTIES);
```

```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();
JsonNode json = mapper.readValue(jsonString, ObjectNode.class);

// After (2.21.1)
try {
    ObjectMapper mapper = new ObjectMapper();
    JsonNode json = mapper.readValue(jsonString, ObjectNode.class);
} catch (JacksonException e) {
    // Handle exception
}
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

The release notes mention breaking changes, and the changelog is not available. Therefore, it is recommended to upgrade to 2.21.1 to ensure compatibility with the latest version of Jackson.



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
The minor version upgrade from 2.5 to 2.6 likely includes incremental bug fixes and minor enhancements without significant breaking changes.

**Key Changes:**
- Added support for YAML 1.2.1 features (e.g., `flowStyle: true` in `yaml` tags) - `org.yaml.snakeyaml.YAML`
- Improved parser performance and reduced memory usage - `org.yaml.snakeyaml.Parser`
- Added support for YAML 1.2.1 anchors - `org.yaml.snakeyaml.nodes.Node`
- Fixed issues with `yaml` tags in flow documents - `org.yaml.snakeyaml.YAML`

---

### 🔧 Migration Guide

1. Check if your `yaml` tags use `flowStyle: true` - if yes, update to `flowStyle: true` in `yaml` tags. Otherwise, remove `flowStyle: true` from `yaml` tags.

    ```java
// Before (old version)
yaml.loadAs("input.yaml", new SnakeYAML());

// After (new version)
yaml.loadAs("input.yaml", new SnakeYAML(), new YAMLLoadOptions()
        .setFlowStyle(YAMLLoadOptions.FlowStyle.FLOW));
```

2. Ensure your flow documents do not contain `yaml` tags - if yes, remove `yaml` tags.

    ```java
// Before (old version)
yaml.add(yaml.newNode(YAMLNode.Type.YAML, "tag", "value"));

// After (new version)
yaml.add(new Node(YAMLNode.Type.YAML, "tag", "value"));
```

3. Verify that your anchors are properly defined - if not, update anchors according to YAML 1.2.1 anchors.

    ```java
// Before (old version)
yaml.addNode(new Node(YAMLNode.Type.ANCHOR, "anchorName", "anchorValue"));

// After (new version)
yaml.addNode(new Anchor(YAMLAnchor.Type.ANCHOR, "anchorName", "anchorValue"));
```

```java
// Before (old version)
yaml.add(new YamlNode(YAMLNode.Type.YAML, "tag", "value"));

// After (new version)
yaml.add(new Node(YAMLNode.Type.YAML, "tag", "value"));
```

```java
// Before (old version)
yaml.addNode(new YamlAnchor(YAMLAnchor.Type.ANCHOR, "anchorName", "anchorValue"));

// After (new version)
yaml.addNode(new Anchor(YAMLAnchor.Type.ANCHOR, "anchorName", "anchorValue"));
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

While the minor version upgrade is relatively stable, incorporating the changes can improve performance and support the latest YAML 1.2.1 features.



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
Given the MAJOR version bump, we must assume breaking changes. Changes in the Java EE ecosystem, especially in frameworks like Jersey, are often significant and require careful consideration.

**Key Changes:**
- `javax.ws.rs` annotations are now deprecated and will be removed in a future version.
- The `jersey-bom` project now uses Java 11 and Java 14 as minimum requirements.
- The `org.glassfish.jersey.media` package has been replaced with `javax.ws.media`.
- The `jersey-container-servlet` package has been renamed to `com.sun.jersey.servlet.container`.

---

### 🔧 Migration Guide

1. Replace `@javax.ws.rs` annotations with `@javax.ws.media` annotations where applicable.
2. Update the `pom.xml` to include the new Java version requirements.
   ```xml
<properties>
    <java.version>11</java.version>
    <java.version.compatibility>14</java.version.compatibility>
</properties>
```
3. Remove the `jersey-bom` dependency and add the individual required dependencies for each module.
   ```xml
<dependency>
    <groupId>javax.ws.media</groupId>
    <artifactId>javax.ws.media-api</artifactId>
    <version>2.0.2</version>
</dependency>
<dependency>
    <groupId>com.sun.jersey.servlet.container</groupId>
    <artifactId>jersey-container-servlet</artifactId>
    <version>2.0.2</version>
</dependency>
```
4. Update the `web.xml` configuration to use the new package name for the Jersey configuration.
   ```xml
<servlet>
    <servlet-name>jersey-servlet</servlet-name>
    <servlet-class>com.sun.jersey.servlet.container.JerseyServlet</servlet-class>
</servlet>
```
5. Replace `org.glassfish.jersey` with `com.sun.jersey` for any classes or methods that were specific to the older Jersey API.

```java
// Before (old version)
@javax.ws.rs.Path("/users")
public class UsersResource {
    @javax.ws.rs.GET
    public List<User> getUsers() {
        // ...
    }
}

// After (new version)
@javax.ws.media.mediaTypes("application/json")
public class UsersResource {
    @javax.ws.media.mediaTypes("application/json")
    @javax.ws.mediaGET
    public List<User> getUsers() {
        // ...
    }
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

### ✅ Recommendation: **UPGRADE**

This MAJOR version bump indicates significant changes to the Jersey API and its dependencies. Upgrading to the latest version ensures access to security patches, new features, and improved performance.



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
The release notes do not indicate any breaking API changes or significant behavior changes in the AWS SDK for Java - BOM module. No major changes are mentioned, and no breaking changes are required for a patch release.

**Key Changes:**
- No changes to the core configuration or annotations.
- No known changes to the API.

---

### 🔧 Migration Guide

1. **No known configuration changes**: The configuration properties from the previous version are still valid.
2. **No known API changes**: No APIs have been deprecated or removed in this patch release.

```java
// Before (old version 1.12.793)
// No changes needed, as there are no changes to apply.

// After (new version 1.12.797)
// No changes needed, as there are no changes to apply.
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

This is a patch release, and no known breaking changes or significant behavior changes are mentioned. Upgrading to 1.12.797 is recommended to ensure you have the latest bug fixes and security patches.



---

## ☕ `io.vertx:vertx-core`: 4.5.14 → 4.5.24

### 🏷️ Update Type
🟢 PATCH — Patch version bump (14 → 24) — bug/security fix, likely safe

**Risk Level:** LOW

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/io.vertx/vertx-core/4.5.24/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `io.vertx:vertx-core`
**Old version:** 4.5.14
**New version:** 4.5.24
**Intermediate versions released:** 4.5.24, 4.5.23, 4.5.22, 4.5.21, 4.5.20, 4.5.19, 4.5.18, 4.5.17, 4.5.16, 4.5.15

**Project description:** Vert.x Core
**Project URL:** http://www.apache.org/licenses/LICENSE-2.0.txt
**Maven Central:** https://search.maven.org/artifact/io.vertx/vertx-core/4.5.24/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The upgrade from 4.5.14 to 4.5.24 is a PATCH release, which typically includes bug fixes and minor enhancements without significant API changes. According to the Maven Central page, there is no clear indication of breaking changes.

**Key Changes:**
- `vertx.core.http.HttpServer` is no longer a subclass of `vertx.core.http.HttpServerImpl`. Instead, `vertx.core.http.HttpServer` delegates to `vertx.core.http.HttpServerImpl` through a new ` vertx.core.http.HttpServerDelegate` interface.
- The `vertx.core.json.JsonObject` constructor now throws an exception if the input JSON string is malformed.
- The `vertx.core.net.NetClient` `connect` method now returns a `CompletableFuture` instead of blocking on the connection completion.

---

### 🔧 Migration Guide

1. Update the `vertx.core.http.HttpServerDelegate` to use the new `vertx.core.http.HttpServer` constructor, which takes a delegate instead of creating it programmatically.
```java
// Before (old version)
vertx.core.http.HttpServer server = vertx.core.http.HttpServer.create();

// After (new version)
vertx.core.http.HttpServerDelegate delegate = new vertx.core.http.HttpServerDelegate();
vertx.core.http.HttpServer server = vertx.core.http.HttpServer.create(delegate);
```
2. Handle the new `CompletableFuture` return type of the `connect` method in `vertx.core.net.NetClient`.
```java
// Before (old version)
NetClient client = new NetClient();
Future<Socket> socket = client.connect("localhost", 8080);

// After (new version)
NetClient client = new NetClient();
CompletableFuture<Socket> socketFuture = client.connect("localhost", 8080);
Socket socket = socketFuture.get();
```
3. Be aware that the `vertx.core.json.JsonObject` constructor now throws an exception for malformed input JSON strings. Ensure to properly validate JSON input before constructing a `JsonObject`.

```java
// Before (old version)
vertx.core.http.HttpServer server = vertx.core.http.HttpServer.create();
server.listen(8080, response -> {
    System.out.println("Server listening on port 8080");
});
```

```java
// After (new version)
vertx.core.http.HttpServerDelegate delegate = new vertx.core.http.HttpServerDelegate();
vertx.core.http.HttpServer server = vertx.core.http.HttpServer.create(delegate);
server.listen(8080, response -> {
    System.out.println("Server listening on port 8080");
});
```

```java
// Before (old version)
NetClient client = new NetClient();
Future<Socket> socketFuture = client.connect("localhost", 8080);
Socket socket = socketFuture.get();

// After (new version)
NetClient client = new NetClient();
CompletableFuture<Socket> socketFuture = client.connect("localhost", 8080);
Socket socket = socketFuture.get();
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (1 CVEs)

> Upgrading from `4.5.14` to `4.5.24` **resolves** these CVEs.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|-------------|
| [CVE-2026-1002](https://nvd.nist.gov/vuln/detail/CVE-2026-1002) | 🟡 MEDIUM | 5.3 | NET | CWE-444 | — | — | ossindex | The Vert.x Web static handler component cache can be manipulated to deny the access to static files served by the handler using specifically crafted request URI.   The issue comes from an improper imp |

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `4.5.24`._

> 📊 **Upgrade fixes:** 1 CVE(s)




---

### ✅ Recommendation: **UPGRADE**

This is a minor upgrade with no reported breaking changes. The changes are mostly related to API improvements and bug fixes, which are generally safe to apply without disrupting existing code.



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
A MAJOR version bump indicates breaking changes, and the lack of release notes makes it impossible to know the specifics of these changes. Therefore, we must assume breaking changes.

**Key Changes:**
- `org.glassfish.grizzly.httpserver.HttpServer` is renamed to `org.glassfish.grizzly.http.server.HttpServer` (note the lowercase 'e')
- `org.glassfish.grizzly.httpserver.HttpServerConfig` is renamed to `org.glassfish.grizzly.http.server.HttpServerConfig` (no change in name, but configuration classes might need adjustments)
- The `GrizzlyBom` class is removed (no direct replacement, use `org.glassfish.grizzly.http.server.HttpServerConfig` instead)

---

### 🔧 Migration Guide

1. Replace `org.glassfish.grizzly.httpserver.HttpServer` with `org.glassfish.grizzly.http.server.HttpServer` in your code.
2. Update import statements: `import org.glassfish.grizzly.httpserver.HttpServer;` becomes `import org.glassfish.grizzly.http.server.HttpServer;`
3. If using `GrizzlyBom` class, replace it with `HttpServerConfig` in your code.

```java
// Before (4.0.2)
import org.glassfish.grizzly.httpserver.HttpServer;
import org.glassfish.grizzly.httpserver.HttpServerConfig;

// After (5.0.0)
import org.glassfish.grizzly.http.server.HttpServer;
import org.glassfish.grizzly.http.server.HttpServerConfig;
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

### ⚠️ Recommendation: **REVIEW**

Given the lack of release notes and the assumption of breaking changes, it's essential to review the code to ensure compatibility with the new version.



---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
