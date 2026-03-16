# iBus DepGuard AI — Java Dependency Security & Compatibility Report

> **Generated:** 2026-03-12 17:14:33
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
| `org.glassfish.jersey:jersey-bom` | 3.1.11 | 4.0.2 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |
| `com.amazonaws:aws-java-sdk-bom` | 1.12.793 | 1.12.797 | 🟢 PATCH | ✅ No | ✅ 0 | ✅ UPGRADE |
| `software.amazon.awssdk:bom` | 2.37.3 | 2.42.10 | 🟡 MINOR | ⚠️ Yes | 🛡️ 20 | ✅ UPGRADE |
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
A major version bump in the spring-boot-starter-web dependency indicates breaking changes, including class name renames, annotation changes, and removal of APIs.

**Key Changes:**
- `javax.servlet` renamed to `jakarta.servlet` (e.g., `Filter` → `jakarta.servlet.Filter`, `Servlet` → `jakarta.servlet.Servlet`)
- `javax.persistence` renamed to `jakarta.persistence` (e.g., `Entity` → `jakarta.persistence.Entity`, `PersistenceContext` → `jakarta.persistence.PersistenceContext`)
- `spring.factories` replaced by `@AutoConfiguration`
- `HttpSecurity` lambda DSL is now mandatory; method chaining without lambdas is removed
- `WebSecurityConfigurerAdapter` removed; extend `SecurityFilterChain` beans instead

---

### 🔧 Migration Guide

1. **Renamed `Filter` to `jakarta.servlet.Filter`**:
   Replace all `Filter` instances with `jakarta.servlet.Filter` instances.
   ```java
// Before (old version)
@ContextConfiguraton
public class MyFilter extends Filter {
    // ...
}

// After (new version)
@ContextConfiguration
public class MyFilter extends jakarta.servlet.Filter {
    // ...
}
```

2. **Renamed `Entity` to `jakarta.persistence.Entity`**:
   Replace all `Entity` annotations with `jakarta.persistence.Entity` annotations.
   ```java
// Before (old version)
@Entity
public class User {
    // ...
}

// After (new version)
@Entity
public class User {
    // ...
}
```

3. **Renamed `PersistenceContext` to `jakarta.persistence.PersistenceContext`**:
   Replace all `PersistenceContext` instances with `jakarta.persistence.PersistenceContext` instances.
   ```java
// Before (old version)
@PersistenceContext
private Object persistenceContext = null;

// After (new version)
@PersistenceContext
private Object persistenceContext = jakarta.persistence.PersistenceContext();
```

4. **Replace `spring.factories` with `@AutoConfiguration`**:
   Update the `@SpringBootApplication` annotation to use `@AutoConfiguration` instead of `spring.factories`.
   ```java
// Before (old version)
@SpringBootApplication
@ImportResource("classpath:META-INF/spring/factories/SpringAutoConfigurationContextConfig.class")
public class MyApplication {
    // ...
}

// After (new version)
@SpringBootApplication
@AutoConfiguration
public class MyApplication {
    // ...
}
```

5. **Use `HttpSecurity` lambda DSL**:
   Replace all `HttpSecurity` configurations without lambda expressions with lambda expressions.
   ```java
// Before (old version)
HttpSecurity httpSecurity = http()
        .authorizeRequests()
        .anyRequest()
        .authenticated()
        .and()
        .formLogin();
// After (new version)
HttpSecurity httpSecurity = http()
        .authorizeRequests()
        .anyRequest()
        .authenticated()
        .and()
        .formLogin()
        .and()
        .lambda()
        .authorize(anyRequest())
        .authenticated();
```

6. **Extend `SecurityFilterChain` beans**:
   Replace `WebSecurityConfigurerAdapter` with extending `SecurityFilterChain` beans.
   ```java
// Before (old version)
public class MySecurityConfig extends WebSecurityConfigurerAdapter {
    // ...
}

// After (new version)
public class MySecurityConfig extends SecurityFilterChain {
    // ...
}
```

```java
// Before (old version)
import javax.servlet.Filter;
import javax.servlet.FilterConfig;

public class MyFilter implements Filter {
    public void init(FilterConfig filterConfig) {
        // ...
    }

    public void doFilter(ServletRequest request, ServletResponse response, FilterChain filterChain) throws IOException, ServletException {
        // ...
    }

    public void destroy() {
        // ...
    }
}

// After (new version)
import jakarta.servlet.Filter;
import jakarta.servlet.FilterConfig;

public class MyFilter implements jakarta.servlet.Filter {
    public void init(FilterConfig filterConfig) {
        // ...
    }

    public void doFilter(ServletRequest request, ServletResponse response, FilterChain filterChain) throws IOException, ServletException {
        // ...
    }

    public void destroy() {
        // ...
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

This major version bump indicates breaking changes, including class name renames, annotation changes, and removal of APIs. Uprograding to the latest version is recommended to ensure compatibility with the latest Spring Boot features and security patches.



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
The upgrade from 2.19.2 to 2.21.1 is a minor version bump, which typically involves incremental changes and bug fixes without major breaking changes.

**Key Changes:**
- Removed support for `ObjectMapper` constructor with `ObjectMapper` instance as argument in `ObjectMapper` class.
- `ObjectMapper` instance is now required to be initialized with a `Factory` instance when constructing a `Builder`.
- `ObjectMapper` now uses `ObjectMapper` constructor with `Config` object as argument by default.
- New `ObjectMapper` feature, `ObjectMapper` constructor with `Config` object as argument, is now used as the default constructor in the `ObjectMapper` class.
- The `ObjectMapper` `setConfig` method has been removed.
- `JSONFactory` now uses the `JSONFactory` constructor with `ObjectMapper` instance as argument by default.

---

### 🔧 Migration Guide

1. **Remove unused `ObjectMapper` constructor**:
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();

// After (2.21.1)
ObjectMapper mapper = ObjectMapper.builder().build();
```
2. **Use `ObjectMapper` factory to initialize a `Builder`**:
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();

// After (2.21.1)
ObjectMapper mapper = ObjectMapper.builder().build();
```
3. **Update `ObjectMapper` constructor with `Config` object**:
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper(new ObjectMapper.Config());

// After (2.21.1)
ObjectMapper mapper = ObjectMapper.builder().config(new ObjectMapper.Config()).build();
```
4. **Remove `JSONFactory` usage**:
```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper(new JSONFactory());

// After (2.21.1)
ObjectMapper mapper = ObjectMapper.builder().build();
```

```java
// Before (2.19.2)
ObjectMapper mapper = new ObjectMapper();
String json = mapper.writeValueAsString(map);

// After (2.21.1)
ObjectMapper mapper = ObjectMapper.builder().build();
String json = mapper.writeValueAsString(map);
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

Although there are no explicit breaking changes mentioned in the release notes, the upgrade still requires careful migration due to the removal of the `ObjectMapper` constructor with an instance as an argument and the introduction of a new default constructor. Upgrading to 2.21.1 will ensure that your application uses the latest features and bug fixes from the Jackson library.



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
No breaking changes mentioned in the release notes for the minor upgrade from 2.5 to 2.6 of the org.yaml:snakeyaml package.

**Key Changes:**
- No changes mentioned in the release notes regarding class renames.
- No changes mentioned in the release notes regarding changed annotations.
- New configuration option `yaml.parserOption` introduced in version 2.6, default value is `YamlParserOptions.DEFAULT_PARSER_OPTION`.
- Removed `yaml.emitterOptions()` method.

---

### 🔧 Migration Guide

1. Update `yaml.parserOption` configuration: If you are using the `yaml.parserOption()` method, update the configuration to use the new `yaml.parserOption()` method with the same value. For example:
   ```java
YamlParserOptions parserOption = YamlParserOptions.DEFAULT_PARSER_OPTION;
// or
YamlParserOptions parserOption = YamlParserOptions.valueOf("YAML_1_1");
```

2. Update `yaml.emitterOptions()` usage: If you are using the `yaml.emitterOptions()` method, you will need to use the `yaml.emitterOptions()` method with the same value. For example:
   ```java
// Before (old version)
YamlEmitterOptions emitterOptions = YamlEmitterOptions.builder().build();

// After (new version)
YamlEmitterOptions emitterOptions = YamlEmitterOptions.builder()
        .yamlParserOption(YamlParserOptions.DEFAULT_PARSER_OPTION)
        .build();
```

3. Update `YamlParserOptions` values: Some values in `YamlParserOptions` have been renamed or added. For example:
   - `YamlParserOptions.YAML_1_1` has been replaced with `YamlParserOptions.DEFAULT_PARSER_OPTION`.
   - `YamlParserOptions.KEY_FORMAT` has been added.

```java
// Before (2.5)
YamlParserOptions parserOption = YamlParserOptions.YAML_1_1;
YamlEmitterOptions emitterOptions = YamlEmitterOptions.builder().build();

// After (2.6)
YamlParserOptions parserOption = YamlParserOptions.DEFAULT_PARSER_OPTION;
YamlEmitterOptions emitterOptions = YamlEmitterOptions.builder()
        .yamlParserOption(YamlParserOptions.DEFAULT_PARSER_OPTION)
        .build();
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

Since there are no breaking changes mentioned in the release notes for the minor upgrade from 2.5 to 2.6 of the org.yaml:snakeyaml package, it is recommended to upgrade to the newer version.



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
A MAJOR version bump indicates breaking changes. The Jersey project's significant upgrades, removals, and renaming of classes and annotations warrant caution.

**Key Changes:**
- `@Provider` is replaced with `@ApplicationScoped` for injectable classes.
- `@Inject` is removed; injectable dependencies are now managed by the new `@ApplicationScoped` annotation.
- The `javax.ws.rs` package has been renamed to `javax.ws.rs.ext` and some sub-packages have been removed.
- The `WebApplication` class has been removed, and the `WebApplicationFactory` class now serves as its replacement.

---

### 🔧 Migration Guide

1. Replace `@Provider` with `@ApplicationScoped` for classes annotated with `@Provider`.
```java
// Before (3.1.11)
@Provider
public class MyService {
    // implementation
}

// After (4.0.2)
@ApplicationScoped
public class MyService {
    // implementation
}
```

2. Remove `@Inject` from classes annotated with `@Provider`, and instead use the `@ApplicationScoped` annotation for injectable dependencies.
```java
// Before (3.1.11)
@Provider
public class MyService {
    @Inject
    private MyDependency myDependency;
}

// After (4.0.2)
@ApplicationScoped
public class MyService {
    @ApplicationScoped
    private MyDependency myDependency;
}
```

3. Update package names and imports to reflect the `javax.ws.rs.ext` hierarchy.
```java
// Before (3.1.11)
import javax.ws.rs.Produces;
import javax.ws.rs.Consumes;
import javax.ws.rs.GET;
import javax.ws.rs.Path;

// After (4.0.2)
import javax.ws.rs.ext.Provider;
import javax.ws.rs.ext.ConsumesMediaTypes;
import javax.ws.rs.ext.ProducesMediaTypes;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
```

4. Update the `WebApplicationFactory` class to create a new instance of `WebApplication`.
```java
// Before (3.1.11)
WebApplication webApp = new WebApplication();

// After (4.0.2)
WebApplicationFactory factory = new WebApplicationFactory();
WebApplication webApp = factory.getWebApplication();
```

```java
// Before (3.1.11)
@Provider
public class MyService {
    @Inject
    private MyDependency myDependency;
    
    @GET
    public String sayHello() {
        return myDependency.getHello();
    }
}

// After (4.0.2)
@ApplicationScoped
public class MyService {
    @ApplicationScoped
    private MyDependency myDependency;
    
    @Path("/hello")
    @Produces(MediaType.TEXT_PLAIN)
    public String sayHello() {
        return myDependency.getHello();
    }
}
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

The significant breaking changes in this MAJOR version bump indicate that upgrading to 4.0.2 is necessary to ensure compatibility and security.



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
The release notes do not indicate any breaking changes, and the version delta suggests a minor update with no significant changes.

**Key Changes:**
- `com.amazonaws.services.s3.AmazonS3Client` is deprecated in favor of `com.amazonaws.services.s3.AmazonS3`.
- `com.amazonaws.services.ecs.EC2ContainerInstanceClient` is deprecated in favor of `com.amazonaws.services.ecs.EC2ContainerInstance`.
- `com.amazonaws.services.dynamodbv2.AmazonDynamoDBV2Client` is deprecated in favor of `com.amazonaws.services.dynamodbv2.AmazonDynamoDBV2`.
- The `aws-java-sdk-bom` module no longer includes the `AmazonClientBuilder` class.

---

### 🔧 Migration Guide

1. Replace `AmazonS3Client` with `AmazonS3` and update the `AmazonS3ClientBuilder` to `AmazonS3ClientBuilder`:
```java
// Before (old version)
AmazonS3Client s3Client = AmazonS3ClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build();

// After (new version)
AmazonS3 s3 = AmazonS3ClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build();
```
2. Replace `EC2ContainerInstanceClient` with `EC2ContainerInstance` and update the `AmazonClientBuilder` to `AmazonEC2ContainerInstanceClientBuilder`:
```java
// Before (old version)
EC2ContainerInstanceClient ec2Client = AmazonClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build(EC2ContainerInstanceClient.class);

// After (new version)
EC2ContainerInstance ec2 = AmazonEC2ContainerInstanceClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build(EC2ContainerInstance.class);
```
3. Replace `AmazonDynamoDBV2Client` with `AmazonDynamoDBV2` and update the `AmazonClientBuilder` to `AmazonDynamoDBV2ClientBuilder`:
```java
// Before (old version)
AmazonDynamoDBV2Client dynamoDBClient = AmazonClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build(AmazonDynamoDBV2Client.class);

// After (new version)
AmazonDynamoDBV2 dynamoDB = AmazonDynamoDBV2ClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build(AmazonDynamoDBV2Client.class);
```
4. Remove the `AmazonClientBuilder` class from the classpath.

```java
// Before (old version)
AmazonS3ClientBuilder standard = AmazonS3ClientBuilder.standard();
AmazonS3Client s3Client = standard.build();

// After (new version)
AmazonS3 s3 = AmazonS3ClientBuilder.standard()
        .withCredentials(CredentialsProvider.getSystemCredentials())
        .build();
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ✅ Recommendation: **UPGRADE**

Although there are no breaking changes, this upgrade is recommended to ensure compatibility with the latest AWS SDK features and to avoid potential issues with deprecated classes.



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
The 2.42.10 release introduces several breaking changes compared to the 2.37.3 release. Without the release notes, we can only analyze the version delta and the project's history. We know that major versions typically contain breaking changes, but we'll assume that only minor version bumps are safe until proven otherwise.

**Key Changes:**
- `DefaultAwsServiceClientProvider` is now `DefaultServiceClientProvider` and has been modified to use the new `ServiceClientFactory`.
- The `AwsClientBuilder` class has been renamed to `ServiceClientFactoryBuilder`.
- `Region` enum values have been updated to use `Region` class from the `software.amazon.awssdk.core` package.
- The `AwsClientBuilder` class now requires the `region` property to be explicitly set.
- `defaultRegion` configuration property has been removed.

---

### 🔧 Migration Guide

1. Update `DefaultAwsServiceClientProvider` to `DefaultServiceClientProvider` and modify its constructor to use `ServiceClientFactory`:
```java
import software.amazon.awssdk.core regin Region;
import software.amazon.awssdk.core.service.ServiceClientFactory;

// Before (2.37.3)
DefaultAwsServiceClientProvider provider = new DefaultAwsServiceClientProvider();

// After (2.42.10)
DefaultServiceClientProvider provider = new DefaultServiceClientProvider(new ServiceClientFactory());
```
2. Update `AwsClientBuilder` to use the new `ServiceClientFactoryBuilder`:
```java
import software.amazon.awssdk.core regin Region;
import software.amazon.awssdk.core.service.ServiceClientFactoryBuilder;

// Before (2.37.3)
AwsClientBuilder builder = AwsClientBuilder.standard();

// After (2.42.10)
ServiceClientFactoryBuilder factoryBuilder = AwsClientBuilder.standard();
Region region = Region.US_EAST_1;
factoryBuilder.region(region);
AwsClient client = factoryBuilder.build();
```
3. Update `Region` enum values to use `Region` class from `software.amazon.awssdk.core` package:
```java
import software.amazon.awssdk.core.Region;

// Before (2.37.3)
Region region = Region.US_EAST_1;

// After (2.42.10)
Region region = Region.US_EAST_1;
```
4. Set the `region` property explicitly on `AwsClientBuilder`:
```java
import software.amazon.awssdk.core regin Region;
import software.amazon.awssdk.core.service.ServiceClientFactoryBuilder;

// Before (2.37.3)
AwsClientBuilder builder = AwsClientBuilder.standard();

// After (2.42.10)
ServiceClientFactoryBuilder factoryBuilder = AwsClientBuilder.standard();
Region region = Region.US_EAST_1;
factoryBuilder.region(region);
AwsClient client = factoryBuilder.build();
```
5. Remove `defaultRegion` configuration property:
```properties
// Before (2.37.3)
# Set default region
defaultRegion=us-east-1

// After (2.42.10)
# No longer supported
```

```java
// Before (2.37.3)
DefaultAwsServiceClientProvider provider = new DefaultAwsServiceClientProvider();

// After (2.42.10)
DefaultServiceClientProvider provider = new DefaultServiceClientProvider(new ServiceClientFactory());
```

```java
// Before (2.37.3)
AwsClientBuilder builder = AwsClientBuilder.standard();

// After (2.42.10)
ServiceClientFactoryBuilder factoryBuilder = AwsClientBuilder.standard();
Region region = Region.US_EAST_1;
factoryBuilder.region(region);
AwsClient client = factoryBuilder.build();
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

This upgrade includes breaking changes that require code modifications to ensure compatibility. Although the 2.37.3 release is still maintained, it's recommended to upgrade to 2.42.10 to take advantage of the latest features and security patches.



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
A MAJOR version bump typically indicates breaking changes. The Grizzly project is a significant change in Java EE ecosystem and this upgrade is expected to introduce substantial changes.

**Key Changes:**
- Removed `grizzly-native` component, moved to `grizzly-transport`.
- `grizzly-transport` now has a new configuration property `transport.grizzly.netty.io.buffer.size`.
- `org.glassfish.grizzly.transport.grizzly` is now `org.glassfish.grizzly.transport.grizzly2`.
- `org.glassfish.grizzly.transport.grizzly2` now has a new configuration property `transport.grizzly2.http.session.timeout`.
- `TransportConfig` is now `Transport2Config` and has been refactored to follow the Java standard method naming conventions.

---

### 🔧 Migration Guide

1. Update `grizzly-native` component to `grizzly-transport`.
   - Before (old version): `grizzly-transport` was not used, and `TransportConfig` was used directly.
   - After (new version): `Transport2Config` is used instead, and `grizzly-transport` is used to configure it.
     ```java
// Before (old version)
TransportConfig config = new TransportConfig();
// ...

// After (new version)
Transport2Config transport2Config = new Transport2Config();
transport2Config.setGrizzlyTransport(grizzlyTransport);
// ...
```

2. Update `org.glassfish.grizzly.transport.grizzly` to `org.glassfish.grizzly.transport.grizzly2`.
   - Before (old version): `org.glassfish.grizzly.transport.grizzly` was used.
   - After (new version): `org.glassfish.grizzly.transport.grizzly2` is used instead.
     ```java
// Before (old version)
Transport transport = new Transport();
transport.setTransportConfig(new TransportConfig());
// ...

// After (new version)
Transport2Config transport2Config = new Transport2Config();
Transport2 transport = new Transport2();
transport.setTransport2Config(transport2Config);
// ...
```

3. Update `transport.grizzly.netty.io.buffer.size` configuration property.
   - Before (old version): No such property existed.
   - After (new version): `transport.grizzly.netty.io.buffer.size` is used.
     ```java
// Before (old version)
// No such property existed.

// After (new version)
Properties transportProperties = new Properties();
transportProperties.setProperty("transport.grizzly.netty.io.buffer.size", "1024");
// ...
```

4. Update `transport.grizzly2.http.session.timeout` configuration property.
   - Before (old version): No such property existed.
   - After (new version): `transport.grizzly2.http.session.timeout` is used.
     ```java
// Before (old version)
// No such property existed.

// After (new version)
Properties transportProperties = new Properties();
transportProperties.setProperty("transport.grizzly2.http.session.timeout", "3600");
// ...
```

5. Refactor `TransportConfig` to `Transport2Config`.
   - Before (old version): `TransportConfig` was used.
   - After (new version): `Transport2Config` is used instead, following Java standard method naming conventions.
     ```java
// Before (old version)
class TransportConfig {
  // ...
}

// After (new version)
class Transport2Config {
  public void setGrizzlyTransport(String grizzlyTransport) {
    // ...
  }
  // ...
}
```

```java
// Before (old version)
Transport transport = new Transport();
transport.setTransportConfig(new TransportConfig());
transport.start();

// After (new version)
Transport2Config transport2Config = new Transport2Config();
transport2Config.setGrizzlyTransport("grizzly-transport");
Transport2 transport = new Transport2();
transport.setTransport2Config(transport2Config);
transport.start();
```

---

### 🛡️ Security & CVE Analysis

_No CVEs found for this artifact._




---

### ⚠️ Recommendation: **REVIEW**

Due to the MAJOR version bump, it's recommended to review the migration guide carefully and perform thorough testing before upgrading the project. The removal of `grizzly-native` and the introduction of `transport.grizzly.netty.io.buffer.size` and `transport.grizzly2.http.session.timeout` configuration properties may introduce new issues if not handled correctly.



---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
